#!/usr/bin/env python3
"""Erzeugt Pressemitteilung, Faktenblatt und beide Press Kits fuer voyzSESSION.

WARUM ES DAS GIBT: bis 1.5.2 wurde das Material jedes Mal von Hand nachgebaut --
die Quell-HTML lag nie im Repo, nur die fertigen PDFs. Wer die naechste Version
ausliefern wollte, musste die Gestaltung aus einem PDF zurueckentwickeln
(Skia/PDF, Subset-Fonts, kein extrahierbarer Text). Beim 1.5.2-Durchgang sind
genau so zwei Abweichungen entstanden -- die gruene Linie unter dem Kopfband
fehlte, Band und Seitenrand waren zu schmal -- und eine dritte war schlimmer:
das Kit trug noch das limegruene Logo von VOR der Markenumstellung.

AUFRUF (im Wurzelverzeichnis des Website-Repos):

    python3 tools/build-press-kit.py

Schreibt press/*.pdf, press/*.zip und zieht press.html auf die neue Version
nach. Danach die vier PDFs ansehen -- der Generator prueft die Gestaltung nicht.

VORAUSSETZUNGEN: Google Chrome (druckt die PDFs) und die Schrift Inter im
System. Beides war schon da, als die 1.5.2-Fassung entstand.
"""
import os, re, shutil, subprocess, zipfile, pathlib, sys

ROOT  = pathlib.Path(__file__).resolve().parent.parent
PRESS = ROOT / "press"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"

VERSION  = "2.2"
VTAG     = "220"                      # Cache-Buster in den Links: ?v=210
DATE_DE  = "14. Dezember 2026"
DATE_EN  = "14 December 2026"
MONTH_DE = "Dezember 2026"
MONTH_EN = "December 2026"

# ---------------------------------------------------------------- Inhalte ----
# Eine Quelle für PDF, Textfassung, Kit-Beilagen UND press.html. Wer hier
# etwas ändert, ändert es ueberall -- vorher liefen die Fassungen auseinander.
# 2.2 (14.12.2026) neu geschrieben, Fakten am Code und an RELEASE-NOTES-2.2.0.md (App-Repo) belegt.
# 2.1 (06.12.2026) neu geschrieben, Fakten am Code und an RELEASE-NOTES-2.1.0.md belegt.
# 2.0 (16./17.11.2026): keine fremden Produktnamen im Text (Nutzerregel 13.10.);
# Schnittstellen-Namen (Stream Deck, MCU) bleiben, sie beschreiben Kompatibilitaet.

DE = {
 "kicker": "PRESSEMITTEILUNG",
 "headline": f"voyzSESSION PRO {VERSION}: Ein Hauptfenster für Bild, Prompter und Skript, Anmeldung per E-Mail-Code und sichere Aufnahme über Stunden",
 "lead": "Version 2.2 der DAW für Sprachproduktion zeigt Video, Prompter und Script Editor als Bereiche eines "
         "Hauptfensters, nimmt viele Spuren über Stunden auf, ohne dass Ton still verloren gehen kann, und meldet "
         "sich per E-Mail-Code statt mit einem Lizenzschlüssel an. Dazu kommen ein Raster mit Rasterwert und "
         "Magnet und eine Transkription, die nur noch auf Wunsch rechnet.",
 "body": [
  f"<b>Siegburg, {DATE_DE}</b> &ndash; pegelWERK veröffentlicht Version {VERSION} von voyzSESSION PRO, der "
  "DAW für Sprachproduktion. Die Anwendung reicht von der Aufnahme gegen Bild und Skript über die "
  "Klangbearbeitung und eine automatische Mischung, die jede Stimme vorher vermisst, bis zur sendefertigen "
  "Datei. Alle dafür nötigen Klangbausteine sind enthalten. Version 2.2 ordnet die Arbeitsfläche neu, macht "
  "die Aufnahme belastbar für lange Produktionen und stellt die Lizenz auf ein Konto um.",

  "Statt einzelner Seiten gibt es jetzt ein Hauptfenster: Video, Prompter und Script Editor sind Bereiche, "
  "die sich einzeln ein- und ausblenden lassen, über Tasten in der Kopfleiste oder per Tastatur. Die "
  "Zeitleiste bleibt immer sichtbar, die Trenner zwischen den Bereichen lassen sich ziehen, und das Projekt "
  "merkt sich die Aufteilung. Das Videofenster für einen zweiten Bildschirm liegt im Menü Fenster.",

  "Bei der Aufnahme geht kein Ton mehr still verloren. Reicht der Platz auf der Platte nicht, sagt "
  "voyzSESSION PRO das vor dem Start; wird er knapp, warnt die Anwendung; ist die Platte voll, endet die "
  "Aufnahme sauber mit allem bis dahin im Take. Kommt die Platte nicht nach, füllt sie die Lücke mit Stille, "
  "damit alle Spuren synchron bleiben, und meldet es. Erreicht ein Take seine Höchstlänge, läuft die Aufnahme "
  "nahtlos im nächsten weiter. Beim STOP steht der Take auch nach Stunden auf vielen Spuren sofort bereit, "
  "und eine unterbrochene Aufnahme kommt nach einem Absturz vollständig zurück. Während der Aufnahme sind "
  "Scharfschalten, Eingänge und das Bearbeiten mit der Maus gesperrt.",

  "Für den Schnitt gibt es ein Raster mit festem Rasterwert von einem Bild bis zu einer Minute und einen "
  "eigenen Magnet-Schalter, der Clips, Marken und den Abspielkopf anzieht. In Projekten mit Bild rücken das "
  "Entfernen von Füllwörtern und das Löschen von Wörtern im Script Editor nicht mehr nach, der Ton bleibt "
  "also am Bild. Die Transkription läuft nur noch, wenn man sie braucht oder einschaltet, und ihre Sprache "
  "lässt sich festlegen. Beim Abspielen blendet die Anwendung Clip-Kanten auf jeder Spur kurz ein und aus, "
  "Loop und Sprung laufen ohne Neustart der Kanalzüge, und auf Intel-Macs rechnet die Transkription rund ein "
  "Drittel schneller.",

  "Die Lizenz hängt jetzt an einem Konto ohne Passwort: Man meldet sich mit der E-Mail-Adresse und einem "
  "Code an, jeder Mac erhält ein Gerätezertifikat und gleicht es in Abständen online ab. Die Testphase dauert "
  "sieben Tage und startet ohne E-Mail-Adresse. Nach der Testphase oder ohne rechtzeitigen Abgleich sind "
  "Speichern und Export gesperrt, die Projekte und die Wiederherstellungskopie bleiben erhalten. Der "
  "Lizenzvertrag liegt in der Anwendung und ist ohne Netz lesbar.",

  "Klangbearbeitung, Mischung und Transkription laufen auf dem eigenen Rechner, es werden keine Projekte in "
  "eine Cloud geladen; ins Netz gehen die Lizenzprüfung und die Abfrage nach Updates. voyzSESSION PRO 2.2 "
  "läuft ab macOS 14 Sonoma, auf Intel-Macs mit einem Prozessor mit AVX2 und FMA. Empfohlen wird ein Mac mit "
  "Apple-Prozessor (M1 oder neuer) und mindestens 16 GB Arbeitsspeicher, weil AUTO MIX, Entrauschen und "
  "Transkription dort deutlich schneller laufen.",
 ],
 "bullets_h": f"NEU IN {VERSION}",
 "bullets": [
  "Hauptfenster mit Video, Prompter und Script Editor als Bereiche, einzeln ein- und ausblendbar, mit ziehbaren Trennern",
  "Aufnahme ohne stillen Tonverlust: Platzprüfung, Meldung bei voller oder zu langsamer Platte, nahtloser Folge-Take, vollständige Wiederherstellung",
  "Lange Mehrspur-Aufnahmen ohne Wartezeit beim STOP, Punch im Lauf genau am Klick",
  "Raster mit Rasterwert und Magnet; Füllwörter und Wörter löschen ohne Nachrücken in Projekten mit Bild",
  "Transkription bei Bedarf mit wählbarer Sprache, auf Intel-Macs rund ein Drittel schneller",
  "Anmeldung per E-Mail-Code, Gerätezertifikat je Mac, Testphase ohne E-Mail, Lizenzvertrag in der Anwendung",
  "Kantenblende auf jeder Spur, Loop und Sprung ohne Neustart der Kanalzüge, abgesicherte MXF-Werkzeuge",
 ],
  "avail_h": "VERFÜGBARKEIT",
 "avail": f"voyzSESSION PRO {VERSION} steht ab sofort auf pegelwerk.com zum Download bereit. Für Bestandskunden "
          "ist das Update kostenlos. Das Abo kostet 29,99 EUR im Monat oder 299 EUR im Jahr, jeweils "
          "inklusive Mehrwertsteuer und monatlich kündbar. Sieben Tage lässt sich die Vollversion "
          "kostenlos testen, ohne Konto und ohne E-Mail-Adresse.",
 "about_h": "ÜBER PEGELWERK",
 "about": "pegelWERK ist eine unabhängige Audio-Software-Schmiede aus Siegburg, Deutschland, gegründet "
          "von Sascha Hömske. Das Lineup umfasst native Apps für macOS, iPadOS und iPhone rund um "
          "Broadcast, Postproduktion und Voiceover. Alle Apps teilen sich dieselbe EBU-R128-DSP-Engine. "
          "Mehr unter pegelwerk.com.",
 "contact": "<b>Pressekontakt</b> Sascha Hömske, pegelWERK &middot; info@pegelwerk.com &middot; Siegburg, "
            "Deutschland &middot; pegelwerk.com",
 "cleared": "Alle Materialien sind zur redaktionellen Verwendung freigegeben.",
 "fs_kicker": "FACT SHEET",
 "fs_title": "voyzSESSION PRO &ndash; Fact Sheet",
 "fs_sub": "Die DAW für Sprachproduktion: Voice-over, Beitrag, Podcast, Hörspiel.",
 "fs_rows": [
  ("Produkt", "voyzSESSION PRO &ndash; DAW für Sprachproduktion mit AUTO MIX und Manual-Modus nach DAW-Standard"),
  ("Kategorie", "Voice-over- und Podcast-Produktion, Audio-Postproduktion, Broadcast-Auslieferung"),
  ("Systeme", "macOS 14 Sonoma oder neuer &middot; empfohlen: Mac mit Apple-Prozessor (M1 oder neuer) und "
              "16 GB Arbeitsspeicher, 32 GB für lange Projekte mit 4K-Video &middot; Intel-Macs mit AVX2 und FMA (alle, für "
              "die Apple macOS 14 anbietet) "
              "&middot; iPadOS als eigene App"),
  ("Arbeitsweisen", "Assist-Modus mit Auto Edit, Auto DSP und AUTO MIX &middot; Manual-Modus mit Kanalzügen, "
                    "Gruppen, AUX-Bussen, VCA-Fadern, Master-Fader und Automation in Read, Touch, Latch, Write und Trim"),
  ("Routing", "Ausgang jeder Spur und jedes Busses frei wählbar (Master, Gruppe, AUX-Bus) &middot; Gruppen in "
              "Gruppen &middot; Sends &middot; Sidechain aus einem AUX-Bus &middot; Laufzeitausgleich über alle Wege"),
  ("Kanalzug", "Neun Module: Restauration (De-Click, De-Plosive), Entrauschen, EQ mit dynamischen Bändern, "
               "Resonanz, De-Esser, Kompressor, De-Breath, Saturate, Hall &middot; Werks- und eigene Presets "
               "&middot; Signalfolge änderbar &middot; Rauschminderung auf jeder Spur &middot; Referenzstimme je Sprecher"),
  ("AUTO MIX", "Analysiert jede Stimme vor dem Mischen (Klangfarbe, Dynamik, S-Schärfe, Atmer, Klicks) und "
               "stellt EQ, Kompressor und De-Esser je Sprecher und O-Ton ein, beim Sprecher zusätzlich De-Breath und "
               "De-Click &middot; für "
               "ungepegeltes Rohmaterial &middot; Pegelziel je Rolle (Sprecher, O-Ton, Musik, Atmo, Stadion u. a.) "
               "&middot; Mischarten Beitrag, Trailer, Doku, Sport, Podcast, Hörbuch und eigene &middot; dynamische "
               "EQ-Bänder mit Seitenkette für Musik und Atmo &middot; Ritt der Stimme als Linie am Take, Ducks als Automation"),
  ("Aufnahme", "Direkt in den Projektordner, 32 Bit Fließkomma &middot; Overdub gegen Video oder Skript &middot; "
               "V-PUNCH, der sprachgesteuerte Ein- und Ausstieg &middot; sprachsynchroner Prompter, auch für "
               "PDF-Skripte &middot; Mehrspur &middot; Kabinenfenster für den Monitor beim Sprecher &middot; "
               "Auto Input, Software- und Hardware-Monitoring &middot; Platzprüfung, Meldung bei voller Platte, nahtloser "
               "Folge-Take, Wiederherstellung unterbrochener Aufnahmen"),
  ("Bearbeitung", "Menü Bearbeiten mit Undo-Verlauf &middot; Bereiche über mehrere Spuren, Zeit einfügen und "
                  "nachrücken &middot; Raster mit Rasterwert (ein Bild bis eine Minute) und Magnet &middot; Blendenformen &middot; Spotten, "
                  "Sync-Punkt, Render in Place &middot; freie Tastaturbefehle &middot; Medienablage mit Suche und "
                  "Vorhören auf Zielpegel &middot; Take auf eine Bildlücke dehnen &middot; Takes je Einsatz &middot; "
                  "Sitzungsvorlagen &middot; Kapitel für Podcasts"),
  ("Plugins", "AU und VST3, Insert-Plätze auf jeder Spur, jeder Gruppe, jedem AUX-Bus und dem Master &middot; "
              "Sidechain-Eingang aus einem AUX-Bus"),
  ("Transkription", "Offline und wortgenau, Sprachmodell im Programm, bei Bedarf, Sprache wählbar &middot; Script-Editor mit korrigierbarem "
                    "Transkript &middot; Untertitel als SubRip (.srt) und WebVTT (.vtt)"),
  ("Lautheitsprofile", "EBU R128, ATSC A/85, ARIB TR-B32, OP-59, CST-RT-040 &middot; Podcast (-16 LUFS), YouTube "
                     "(-14 LUFS), Hörbuch, Doku, Sport &middot; Studio 0 dB ohne Normalisierung"),
  ("Auslieferung", "MXF mit 8 oder 16 Tonspuren und freier Belegung, Bild unverändert durchgereicht, nicht "
                   "ersetzte Tonspuren der Quelle bitgleich &middot; Profile für ARD/ZDF HDF01a, ARIB RDD9 und "
                   "CST AS-10 &middot; Stems je Gruppe und AUX-Bus, jede Spur einzeln mit wählbarem Abgriff "
                   "&middot; Export-Warteschlange &middot; Video-Mux &middot; WAV, AIFF, FLAC, AAC, MP3, MP2 "
                   "und Opus &middot; MP3 mit Kapitelmarken &middot; Musikmeldung (CSV, PDF)"),
  ("Austausch", "AAF-Import und AAF-Export mit Medien &middot; AES31-3-Schnittliste (ADL) &middot; "
                "BWF-Zeitstempel &middot; Feldrekorder-Kanäle suchen &middot; Reconform aus Bild-EDL"),
  ("Schnittstellen", "Virtuelle Kamera und virtuelles Audiogerät &middot; Mackie MCU &middot; Elgato Stream Deck "
                     "&middot; OSC"),
  ("Sprachen", "Deutsch, Englisch, Französisch, Spanisch, Italienisch, Portugiesisch"),
  ("Datenschutz", "Klangbearbeitung, Mischung und Transkription laufen lokal: kein Cloud-Sync, kein Upload, "
                  "kein Streaming &middot; ins Netz gehen nur Lizenzprüfung und Update-Abfrage"),
  ("Technik", "Nativ in C++"),
  ("Lizenz", "Konto ohne Passwort, Anmeldung per E-Mail-Code &middot; Gerätezertifikat je Mac mit "
             "Online-Abgleich &middot; Lizenzvertrag in der Anwendung"),
  ("Preis", "Abo 29,99 EUR im Monat oder 299 EUR im Jahr, inkl. MwSt., monatlich kündbar &middot; sieben Tage "
            "kostenlos testen, ohne Konto und ohne E-Mail"),
  ("Version", f"{VERSION} ({MONTH_DE})"),
  ("Hersteller", "pegelWERK &ndash; Sascha Hömske, Siegburg, Deutschland"),
  ("Web", "pegelwerk.com &middot; info@pegelwerk.com"),
 ],
 "card_summary": f"Stand {MONTH_DE}, Version {VERSION}. Die DAW für Sprachproduktion mit einem Hauptfenster "
                 "für Video, Prompter und Script Editor, Aufnahmen über Stunden ohne stillen Tonverlust, Raster mit "
                 "Magnet und Anmeldung per E-Mail-Code. Ab macOS 14, kostenloses Update für Bestandskunden.",
}

EN = {
 "kicker": "PRESS RELEASE",
 "headline": f"voyzSESSION PRO {VERSION}: One main window for picture, prompter and script, sign-in with an e-mail code and safe recording for hours",
 "lead": "Version 2.2 of the DAW for voice production shows video, prompter and Script Editor as panes of one "
         "main window, records many tracks for hours without any audio getting lost silently, and signs in with "
         "an e-mail code instead of a licence key. Also new are a grid with a grid value and a magnet, and a "
         "transcription that only runs when asked to.",
 "body": [
  f"<b>Siegburg, {DATE_EN}</b> &ndash; pegelWERK releases version {VERSION} of voyzSESSION PRO, the DAW for "
  "voice production. The application covers recording against picture and script, sound processing and an "
  "automatic mix that measures every voice first, all the way to the finished broadcast file. Every sound "
  "processor the work needs is included. Version 2.2 reorganises the workspace, makes recording robust for "
  "long productions and moves the licence to an account.",

  "Instead of separate pages there is now one main window: video, prompter and Script Editor are panes that "
  "can be shown or hidden one by one, with keys in the header or from the keyboard. The timeline always stays "
  "visible, the dividers between the panes can be dragged, and the project remembers the layout. The video "
  "window for a second screen is in the Window menu.",

  "No audio gets lost silently while recording any more. If the disk does not have enough room, voyzSESSION "
  "PRO says so before the start; when space runs low, the application warns; when the disk is full, the "
  "recording ends cleanly with everything up to that point in the take. If the disk cannot keep up, the gap is "
  "filled with silence so all tracks stay in sync, and the application reports it. When a take reaches its "
  "maximum length, recording continues seamlessly in the next one. On STOP the take is ready at once, even "
  "after hours on many tracks, and an interrupted recording comes back completely after a crash. While "
  "recording, arming, inputs and editing with the mouse are locked.",

  "For editing there is a grid with a fixed grid value from one frame to one minute and a separate magnet "
  "switch that pulls to clips, markers and the playhead. In projects with picture, removing fillers and "
  "deleting words in the Script Editor no longer ripple, so the audio stays with the picture. Transcription "
  "only runs when needed or switched on, and its language can be set. During playback the application fades "
  "clip edges briefly on every track, loop and jump run without restarting the channel strips, and on Intel "
  "Macs transcription runs about a third faster.",

  "The licence now lives in an account without a password: you sign in with your e-mail address and a code, "
  "every Mac gets a device certificate and checks it online at intervals. The trial lasts seven days and "
  "starts without an e-mail address. After the trial or without a timely check, saving and export are locked; "
  "the projects and the recovery copy are kept. The licence agreement is part of the application and can be "
  "read offline.",

  "Sound processing, mixing and transcription run on your own machine, no projects are uploaded to a cloud; "
  "only the licence check and the update check go online. voyzSESSION PRO 2.2 runs on macOS 14 Sonoma or "
  "later, on Intel Macs with a processor with AVX2 and FMA. A Mac with Apple silicon (M1 or newer) and at "
  "least 16 GB of memory is recommended, because AUTO MIX, noise reduction and transcription run much faster "
  "there.",
 ],
 "bullets_h": f"NEW IN {VERSION}",
 "bullets": [
  "Main window with video, prompter and Script Editor as panes, each shown or hidden on its own, with draggable dividers",
  "Recording without silent audio loss: space check, notice on a full or too slow disk, seamless next take, complete recovery",
  "Long multitrack recordings without a wait on STOP, punch in on the fly exactly at the click",
  "Grid with grid value and magnet; removing fillers and words without ripple in projects with picture",
  "Transcription on demand with a selectable language, about a third faster on Intel Macs",
  "Sign-in with an e-mail code, device certificate per Mac, trial without e-mail, licence agreement in the application",
  "Edge fades on every track, loop and jump without restarting the channel strips, hardened MXF tools",
 ],
  "avail_h": "AVAILABILITY",
 "avail": f"voyzSESSION PRO {VERSION} is available for download at pegelwerk.com. The update is free for existing "
          "customers. The subscription costs EUR 29.99 per month or EUR 299 per year, VAT included, cancellable "
          "monthly. The full version can be tried free for seven days, no account and no email address "
          "needed.",
 "about_h": "ABOUT PEGELWERK",
 "about": "pegelWERK is an independent audio software company based in Siegburg, Germany, founded by Sascha "
          "Hömske. The lineup covers native apps for macOS, iPadOS and iPhone around broadcast, post production "
          "and voice-over. All apps share the same EBU R128 DSP engine. More at pegelwerk.com.",
 "contact": "<b>Press contact</b> Sascha Hömske, pegelWERK &middot; info@pegelwerk.com &middot; Siegburg, "
            "Germany &middot; pegelwerk.com",
 "cleared": "All materials are cleared for editorial use.",
 "fs_kicker": "FACT SHEET",
 "fs_title": "voyzSESSION PRO &ndash; Fact Sheet",
 "fs_sub": "The DAW for voice production: voice-over, reporting, podcast, radio drama.",
 "fs_rows": [
  ("Product", "voyzSESSION PRO &ndash; DAW for voice production with AUTO MIX and a manual mode built to DAW standard"),
  ("Category", "Voice-over and podcast production, audio post production, broadcast delivery"),
  ("Systems", "macOS 14 Sonoma or later &middot; recommended: Mac with Apple silicon (M1 or newer) and 16 GB of "
              "memory, 32 GB for long projects with 4K video &middot; Intel Macs with AVX2 and FMA (all for which Apple "
              "offers macOS 14) &middot; iPadOS as a "
              "separate app"),
  ("Modes", "Assist mode with auto edit, auto DSP and AUTO MIX &middot; manual mode with channel strips, groups, "
            "AUX buses, VCA faders, master fader and automation in read, touch, latch, write and trim"),
  ("Routing", "Output of every track and bus freely selectable (master, group, AUX bus) &middot; groups into "
              "groups &middot; sends &middot; sidechain from an AUX bus &middot; delay compensation across all paths"),
  ("Channel strip", "Nine modules: restoration (de-click, de-plosive), noise reduction, EQ with dynamic bands, "
                    "resonance, de-esser, compressor, de-breath, saturate, reverb &middot; factory and user presets "
                    "&middot; signal order can be changed &middot; noise reduction on every track &middot; reference voice per narrator"),
  ("AUTO MIX", "Analyses every voice before mixing (timbre, dynamics, sibilance, breaths, clicks) and sets EQ, "
               "compressor and de-esser per narrator and original sound, plus de-breath and de-click on the narrator "
               "&middot; for "
               "unlevelled raw material &middot; level target per role (narrator, original sound, music, ambience, "
               "stadium and more) &middot; mix styles report, trailer, documentary, sport, podcast, audiobook and your own "
               "&middot; dynamic EQ bands with sidechain for music and ambience &middot; voice ride as a line on the "
               "take, ducks as automation"),
  ("Recording", "Straight into the project folder, 32-bit float &middot; overdub against video or script &middot; "
                "V-PUNCH, the voice-driven punch in and out &middot; speech-synced prompter, PDF scripts included "
                "&middot; multitrack &middot; booth window for the narrator's monitor &middot; auto input, "
                "software and hardware monitoring &middot; space check, notice on a full disk, seamless next take, "
                "recovery of interrupted recordings"),
  ("Editing", "Edit menu with undo history &middot; ranges across several tracks, insert and ripple delete time "
              "&middot; grid with a grid value (one frame to one minute) and magnet &middot; fade shapes &middot; spot, sync point, render in place "
              "&middot; free keyboard shortcuts &middot; media pool with search and auditioning at target level "
              "&middot; fit a take to a picture gap &middot; takes per cue &middot; session templates &middot; "
              "podcast chapters"),
  ("Plugins", "AU and VST3, insert slots on every track, group, AUX bus and the master &middot; sidechain input "
              "from an AUX bus"),
  ("Transcription", "Offline and word-accurate, speech model built in, on demand, language selectable &middot; script editor with correctable "
                    "transcript &middot; subtitles as SubRip (.srt) and WebVTT (.vtt)"),
  ("Loudness profiles", "EBU R128, ATSC A/85, ARIB TR-B32, OP-59, CST-RT-040 &middot; podcast (-16 LUFS), YouTube "
                        "(-14 LUFS), audiobook, documentary, sport &middot; studio 0 dB without normalisation"),
  ("Delivery", "MXF with 8 or 16 sound tracks and free allocation, picture passed through unchanged, source "
               "tracks not replaced stay bit-identical &middot; profiles for ARD/ZDF HDF01a, ARIB RDD9 and CST "
               "AS-10 &middot; stems per group and AUX bus, every track on its own with a selectable tap &middot; "
               "export queue &middot; video mux &middot; WAV, AIFF, FLAC, AAC, MP3, MP2 and Opus &middot; MP3 "
               "with chapter marks &middot; music cue sheet (CSV, PDF)"),
  ("Exchange", "AAF import and AAF export with media &middot; AES31-3 edit list (ADL) &middot; BWF time stamps "
               "&middot; find field recorder channels &middot; reconform from picture EDL"),
  ("Interfaces", "Virtual camera and virtual audio device &middot; Mackie MCU &middot; Elgato Stream Deck "
                 "&middot; OSC"),
  ("Languages", "German, English, French, Spanish, Italian, Portuguese"),
  ("Privacy", "Sound processing, mixing and transcription run locally: no cloud sync, no upload, no streaming "
              "&middot; only the licence check and the update check go online"),
  ("Technology", "Native C++"),
  ("Licence", "Account without a password, sign-in with an e-mail code &middot; device certificate per Mac "
              "with an online check &middot; licence agreement in the application"),
  ("Price", "Subscription EUR 29.99 per month or EUR 299 per year, VAT included, cancellable monthly &middot; "
            "seven-day free trial, no account and no email"),
  ("Version", f"{VERSION} ({MONTH_EN})"),
  ("Vendor", "pegelWERK &ndash; Sascha Hömske, Siegburg, Germany"),
  ("Web", "pegelwerk.com &middot; info@pegelwerk.com"),
 ],
 "card_summary": f"As of {MONTH_EN}, version {VERSION}. The DAW for voice production with one main window for "
                 "video, prompter and Script Editor, recording for hours without silent audio loss, a grid with "
                 "magnet and sign-in with an e-mail code. macOS 14 or later, free update for existing customers.",
}

# ------------------------------------------------------------- Gestaltung ----
# Hausfarbe am 1.5.2-PDF abgemessen (#4FB99A), nicht geraten. Das Kopfband
# blutet über negative Raender aus dem Satzspiegel heraus; @page traegt die
# Raender, damit Folgeseiten denselben Rand bekommen.

CSS = """
/* Seitenrand 0 + Innenabstand im Satz: NUR so blutet das Kopfband bis an die
   Blattkante. Chrome druckt NICHTS ausserhalb des Seitenrand-Kastens, negative
   Raender werden abgeschnitten (am 21.09.2026 gemessen). Nebenwirkung, die das
   Original genauso hat: Folgeseiten beginnen buendig oben. */
@page { size: A4; margin: 14mm 0 16mm; }
/* Erste Seite oben ohne Rand (Kopfband bis an die Kante), unten mit Rand; Folgeseiten
   mit Rand oben und unten (17.11.2026: der Text lief unten bis an die Blattkante, und
   Seite 2 begann buendig oben). */
@page :first { margin: 0 0 16mm; }
* { box-sizing: border-box; }
body { margin:0; padding:0 16mm 18mm; font-family:'Inter', -apple-system, sans-serif;
       font-size:9.6pt; line-height:1.5; color:#23232a;
       -webkit-print-color-adjust:exact; print-color-adjust:exact; }
.band { background:#0a0a0b; color:#fff; margin:0 -16mm; padding:10mm 16mm 7mm;
        display:flex; align-items:center; justify-content:space-between;
        border-bottom:3px solid #4fb99a; }
.band img { width:52mm; }
.kicker { color:#4fb99a; font-size:7.6pt; font-weight:700; letter-spacing:.22em; }
h1 { font-size:20pt; line-height:1.2; margin:9mm 0 4mm; color:#0a0a0b; letter-spacing:-.01em; }
.lead { font-size:11.4pt; line-height:1.45; color:#7c7c88; margin:0 0 6mm; }
p { margin:0 0 3.6mm; break-inside:avoid; orphans:3; widows:3; }
li, .box, tr { break-inside:avoid; }
h2 { break-after:avoid; }
h2 { color:#4fb99a; font-size:8pt; font-weight:700; letter-spacing:.22em;
     margin:8mm 0 3mm; text-transform:uppercase; }
ul { margin:0; padding:0; list-style:none; }
li { position:relative; padding-left:6mm; margin-bottom:2.6mm; }
li::before { content:''; position:absolute; left:0; top:1.55mm;
             width:1.9mm; height:1.9mm; background:#4fb99a; }
.box { background:#f4f6f5; border-left:3px solid #4fb99a; padding:4mm 5mm; margin:4mm 0 0; }
.box p { margin:0; }
.foot { margin-top:9mm; padding-top:3mm; border-top:1px solid #dcdce2;
        font-size:8pt; color:#7c7c88; }
.foot p { margin:0 0 1mm; }
table { width:100%; border-collapse:collapse; margin-top:7mm; }
td { vertical-align:top; padding:2.8mm 0; border-top:1px solid #e4e4ea; }
tr:first-child td { border-top:none; }
td.k { width:34mm; padding-right:5mm; color:#4fb99a; font-weight:700;
       font-size:8pt; letter-spacing:.06em; }
"""

def page(kicker, inner):
    logo = (ROOT / "logo-lockup-2.svg").as_uri()
    return f"""<!doctype html><html lang="de"><meta charset="utf-8">
<style>{CSS}</style>
<div class="band"><img src="{logo}" alt="pegelWERK"><span class="kicker">{kicker}</span></div>
{inner}</html>"""

def release_html(t):
    body = "".join(f"<p>{p}</p>" for p in t["body"])
    bl   = "".join(f"<li>{b}</li>" for b in t["bullets"])
    return page(t["kicker"], f"""
<h1>{t['headline']}</h1>
<p class="lead">{t['lead']}</p>
{body}
<h2>{t['bullets_h']}</h2><ul>{bl}</ul>
<h2>{t['avail_h']}</h2><div class="box"><p>{t['avail']}</p></div>
<h2>{t['about_h']}</h2><p>{t['about']}</p>
<div class="foot"><p>{t['contact']}</p><p>{t['cleared']}</p></div>""")

def factsheet_html(t):
    rows = "".join(f'<tr><td class="k">{k}</td><td>{v}</td></tr>' for k, v in t["fs_rows"])
    return page(t["fs_kicker"], f"""
<h1>{t['fs_title']}</h1>
<p class="lead">{t['fs_sub']}</p>
<table>{rows}</table>
<div class="foot"><p>{t['contact']}</p><p>{t['cleared']}</p></div>""")

# ------------------------------------------------------------- Textfassung ---
def plain(s):
    s = re.sub(r"<[^>]+>", "", s)
    for a, b in [("&ndash;", "-"), ("&middot;", "-"), ("&bdquo;", '"'), ("&ldquo;", '"'),
                 ("&rdquo;", '"'), ("&amp;", "&")]:
        s = s.replace(a, b)
    return s

def release_txt(t):
    out = [t["kicker"], "", plain(t["headline"]), "", plain(t["lead"]), ""]
    out += [plain(p) for p in t["body"]]
    out += ["", t["bullets_h"], ""] + ["- " + plain(b) for b in t["bullets"]]
    out += ["", t["avail_h"], "", plain(t["avail"])]
    out += ["", t["about_h"], "", plain(t["about"])]
    out += ["", plain(t["contact"]), plain(t["cleared"])]
    return "\n".join(out) + "\n"

def factsheet_md(t):
    out = [f"# {plain(t['fs_title'])}", "", f"**{plain(t['fs_sub'])}**", ""]
    out += [f"- **{k}:** {plain(v)}" for k, v in t["fs_rows"]]
    return "\n".join(out) + "\n"

def readme(lang, t):
    rel = "Pressemitteilung zu Version" if lang == "de" else "press release for version"
    fs  = "Fact Sheet" if lang == "de" else "fact sheet"
    bp  = "Kurzprofil pegelWERK" if lang == "de" else "pegelWERK boilerplate"
    ic  = "App-Icon (1024x1024)" if lang == "de" else "app icon (1024x1024)"
    sc  = "Screenshot" if lang == "de" else "screenshot"
    lg  = "Hersteller-Logo" if lang == "de" else "vendor logo"
    hd  = "Inhalt:" if lang == "de" else "Contents:"
    ct  = "Pressekontakt" if lang == "de" else "Press contact"
    return (f"# pegelWERK voyzSESSION PRO — Press Kit ({lang.upper()})\n\n{hd}\n"
            f"- press-release.pdf / .txt — {rel} {VERSION}\n"
            f"- fact-sheet.pdf / .md — {fs}\n"
            f"- boilerplate.txt — {bp}\n"
            f"- assets/voyzsession-icon.png — {ic}\n"
            f"- assets/voyzsession-hero.png — {sc}\n"
            f"- assets/pegelwerk-logo.png — {lg}\n\n"
            f"{plain(t['cleared'])}\n{ct}: Sascha Hömske · info@pegelwerk.com · pegelwerk.com\n")

# ------------------------------------------------------------------ Bauen ----
def to_pdf(html, out):
    tmp = pathlib.Path("/tmp") / (out.stem + ".html")
    tmp.write_text(html, encoding="utf-8")
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    "--virtual-time-budget=4000", f"--print-to-pdf={out}", tmp.as_uri()],
                   check=True, capture_output=True)
    print(f"    {out.name}  {out.stat().st_size:,} Bytes")

def build():
    if not pathlib.Path(CHROME).exists():
        sys.exit("Google Chrome fehlt - es druckt die PDFs.")
    for lang, t in (("de", DE), ("en", EN)):
        print(f"==> {lang.upper()}")
        to_pdf(release_html(t),   PRESS / f"voyzsession-press-release-{lang}.pdf")
        to_pdf(factsheet_html(t), PRESS / f"voyzsession-fact-sheet-{lang}.pdf")

        stage = pathlib.Path("/tmp") / f"kit-{lang}" / lang
        shutil.rmtree(stage.parent, ignore_errors=True)
        (stage / "assets").mkdir(parents=True)
        (stage / "README.md").write_text(readme(lang, t), encoding="utf-8")
        (stage / "boilerplate.txt").write_text(plain(t["about"]) + "\n", encoding="utf-8")
        (stage / "fact-sheet.md").write_text(factsheet_md(t), encoding="utf-8")
        (stage / "press-release.txt").write_text(release_txt(t), encoding="utf-8")
        shutil.copy(PRESS / f"voyzsession-fact-sheet-{lang}.pdf",   stage / "fact-sheet.pdf")
        shutil.copy(PRESS / f"voyzsession-press-release-{lang}.pdf", stage / "press-release.pdf")
        # Bildmaterial IMMER aus press/assets/ - eine eigene Kopie im Kit ist
        # genau der Weg, auf dem Redaktionen bis 1.5.1 das alte Logo bekamen.
        for src, dst in (("pegelwerk-logo.png", "pegelwerk-logo.png"),
                         ("voyzsession-hero.png", "voyzsession-hero.png"),
                         ("voyzsession-icon.png", "voyzsession-icon.png")):
            shutil.copy(PRESS / "assets" / src, stage / "assets" / dst)

        zpath = PRESS / f"pegelwerk-voyzsession-press-kit-{lang}.zip"
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(stage.rglob("*")):
                if f.is_file():
                    z.write(f, f.relative_to(stage.parent))
        print(f"    {zpath.name}  {zpath.stat().st_size:,} Bytes")

def patch_html():
    p = ROOT / "press.html"
    s = p.read_text(encoding="utf-8")
    before = s
    # NUR die Presse-Dateien. Ein blankes \?v=\d+ erwischt auch die
    # Favicon- und og:image-Marker -- die sind seitenweit und haben mit
    # der Programmversion nichts zu tun (am 21.09.2026 einmal passiert).
    # NUR die sechs voyzSESSION-Dateien. Ein blankes \?v=\d+ erwischt die
    # seitenweiten Favicon-Marker, und /press/ allein auch die Anhaenge der
    # ANDEREN Produkte -- beides am 21.09.2026 einmal passiert.
    s = re.sub(r"(/press/(?:pegelwerk-)?voyzsession-[A-Za-z0-9._-]+)\?v=\d+",
               rf"\g<1>?v={VTAG}", s)
    s = re.sub(r'(<div class="card-meta">pegelWERK voyzSESSION)(?: PRO)? [\d.]+(</div>)',
               rf"\g<1> PRO {VERSION}\g<2>", s)
    # Die beiden Prosa-Felder stehen dreimal (sichtbarer Text + zwei Tabellen).
    s = re.sub(r'(data-i18n="latest_h">)[^<]*(</div>)',
               lambda m: m.group(1) + plain(DE["headline"]) + m.group(2), s)
    s = re.sub(r'(data-i18n="latest_p">)[^<]*(</p>)',
               lambda m: m.group(1) + plain(DE["card_summary"]) + m.group(2), s)
    for tbl, t in (("de", DE), ("en", EN)):
        start = s.index(f"\n {tbl}: {{")
        end   = s.index("\n }", start)
        chunk = s[start:end]
        chunk = re.sub(r"(latest_h: ')[^']*(')", lambda m, t=t: m.group(1) + plain(t["headline"]) + m.group(2), chunk)
        chunk = re.sub(r"(latest_p: ')[^']*(')", lambda m, t=t: m.group(1) + plain(t["card_summary"]) + m.group(2), chunk)
        s = s[:start] + chunk + s[end:]
    p.write_text(s, encoding="utf-8")
    print("==> press.html", "geändert" if s != before else "unveraendert")

if __name__ == "__main__":
    build()
    patch_html()
    print(f"\nFertig. Jetzt die vier PDFs ANSEHEN - der Generator prueft keine Gestaltung.")
