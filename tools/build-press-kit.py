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

VERSION  = "2.1"
VTAG     = "210"                      # Cache-Buster in den Links: ?v=210
DATE_DE  = "6. Dezember 2026"
DATE_EN  = "6 December 2026"
MONTH_DE = "Dezember 2026"
MONTH_EN = "December 2026"

# ---------------------------------------------------------------- Inhalte ----
# Eine Quelle für PDF, Textfassung, Kit-Beilagen UND press.html. Wer hier
# etwas ändert, ändert es ueberall -- vorher liefen die Fassungen auseinander.
# 2.1 (06.12.2026) neu geschrieben, Fakten am Code und an RELEASE-NOTES-2.1.0.md belegt.
# 2.0 (16./17.11.2026): keine fremden Produktnamen im Text (Nutzerregel 13.10.);
# Schnittstellen-Namen (Stream Deck, MCU) bleiben, sie beschreiben Kompatibilitaet.

DE = {
 "kicker": "PRESSEMITTEILUNG",
 "headline": f"voyzSESSION PRO {VERSION}: Gruppen, AUX-Busse und Sidechain für die Sprachproduktion, Auslieferung in Stems und Einzelspuren",
 "lead": "Version 2.1 erweitert die DAW für Sprachproduktion um freies Routing mit Gruppen, AUX-Bussen und "
         "Seitenkette, ein vollständiges Menü Bearbeiten und eine Auslieferung, die Mischung, Stems und "
         "Einzelspuren in einem Durchgang schreibt. Der AUTO MIX nutzt das neue Routing selbst: Er macht dem "
         "Sprecher mit dynamischen EQ-Bändern Platz, die im Manual-Modus sichtbar und änderbar sind.",
 "body": [
  f"<b>Siegburg, {DATE_DE}</b> &ndash; pegelWERK veröffentlicht Version {VERSION} von voyzSESSION PRO, der "
  "DAW für Sprachproduktion. Die Anwendung reicht von der Aufnahme gegen Bild und Skript über die "
  "Klangbearbeitung und eine automatische Mischung, die jede Stimme vorher vermisst, bis zur sendefertigen "
  "Datei. Alle dafür nötigen Klangbausteine sind enthalten. Version 2.1 erweitert vor allem die Arbeit im "
  "Manual-Modus, den Tonprofis zum Editieren und Mischen nutzen, und die Auslieferung.",

  "Jede Spur und jeder Bus lässt sich jetzt frei auf den Master, eine Gruppe oder einen AUX-Bus schalten. "
  "Gruppen dürfen in Gruppen laufen, Sends führen auf AUX-Busse mit eigenem Kanalzug und eigenen "
  "Insert-Plätzen, und die Laufzeiten aller Wege gleicht die Anwendung aus. Dazu kommen VCA-Fader, "
  "verknüpfte Spuren, MONO und DIM am Master, Polaritätsumkehr sowie Solo- und Aufnahmeschutz. Ein "
  "Lautheitsverlauf unter den Spuren zeigt Momentan- und Kurzzeitlautheit der Mischung gegen das Ziel "
  "des Lautheitsprofils.",

  "Der Eingang eines AUX-Busses kann als Seitenkette dienen, für Plugins ebenso wie für die dynamischen "
  "Bänder des eingebauten EQ. Der AUTO MIX nutzt das: In den Mischarten Trailer und Beitrag gibt er Musik "
  "und Atmo dynamische EQ-Bänder, die nur in den Frequenzen der Stimme nachgeben, solange Sprecher oder "
  "O-Ton zu hören sind. Die Musik bleibt dadurch voller. Im Manual-Modus stehen diese Bänder als "
  "gewöhnliche Einstellung im EQ und lassen sich ändern. Wer nach dem AUTO MIX die Fader nach Gehör "
  "zieht, kann das Ergebnis als eigene Mischart sichern.",

  "Neu ist außerdem ein vollständiges Menü Bearbeiten mit Undo-Verlauf, Ausschneiden, Bereichen über "
  "mehrere Spuren, Zeit einfügen und nachrücken, Einrasten in Sekunden oder Frames, Blendenformen, "
  "Spotten und Render in Place. Tastaturbefehle lassen sich frei belegen. Für die Nachvertonung gibt es "
  "einen Vorzähler mit Pieptönen und einen Streamer im Bild sowie eine Take-Liste je Einsatz mit "
  "Bewertung. Rauschminderung steht jetzt auf jeder Spur zur Verfügung.",

  "Beim Export schreibt voyzSESSION PRO neben der Mischung auf Wunsch jede Spur einzeln, mit wählbarem "
  "Abgriff vom unbearbeiteten Schnitt bis zum Spurausgang, und jede Gruppe und jeden AUX-Bus als Stem. "
  "Gruppen und Busse lassen sich in der MXF-Belegung als eigene Tonspur ausgeben, bei bis zu 16 Tonspuren "
  "und Lieferprofilen unter anderem für ARD und ZDF. Eine Export-Warteschlange arbeitet mehrere Projekte "
  "nacheinander ab. Für den Austausch mit Schnitt und Mischung kommen ein AAF-Export mit Medien, eine "
  "Musikmeldung als CSV und PDF, das Lesen von BWF-Zeitstempeln, die Suche nach passenden "
  "Feldrekorder-Kanälen und ein Reconform nach geändertem Bildschnitt hinzu.",

  "Alle Berechnungen laufen auf dem eigenen Rechner, es werden keine Daten in eine Cloud geladen. "
  "voyzSESSION PRO 2.1 läuft ab macOS 14 Sonoma. Empfohlen wird ein Mac mit Apple-Prozessor (M1 oder "
  "neuer) und mindestens 16 GB Arbeitsspeicher, weil AUTO MIX, Entrauschen und Transkription dort "
  "deutlich schneller laufen.",
 ],
 "bullets_h": f"NEU IN {VERSION}",
 "bullets": [
  "Freies Routing: Ausgang jeder Spur und jedes Busses wählbar, Gruppen in Gruppen, AUX-Busse mit Sends, Laufzeitausgleich über alle Wege",
  "Sidechain aus einem AUX-Bus für Plugins und für die dynamischen Bänder des eingebauten EQ",
  "AUTO MIX macht dem Sprecher mit dynamischen EQ-Bändern Platz, im Manual-Modus sichtbar und änderbar; eigene Mischarten aus den Fadern",
  "Mixer mit VCA-Fadern, verknüpften Spuren, MONO und DIM, Polarität, Solo- und Aufnahmeschutz und Lautheitsverlauf als Bahn",
  "Menü Bearbeiten mit Undo-Verlauf, Bereichen über mehrere Spuren, Zeit einfügen, Einrasten, Blendenformen, Render in Place und freien Tastaturbefehlen",
  "Auslieferung in Stems und Einzelspuren mit wählbarem Abgriff, Gruppen in der MXF-Belegung, Export-Warteschlange über mehrere Projekte",
  "Austausch: AAF-Export mit Medien, Musikmeldung, BWF-Zeitstempel, Feldrekorder-Kanäle, Reconform",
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
              "16 GB Arbeitsspeicher, 32 GB für lange Projekte mit 4K-Video &middot; Intel-Macs laufen weiterhin "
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
               "Auto Input, Software- und Hardware-Monitoring"),
  ("Bearbeitung", "Menü Bearbeiten mit Undo-Verlauf &middot; Bereiche über mehrere Spuren, Zeit einfügen und "
                  "nachrücken &middot; Einrasten in Sekunden oder Frames &middot; Blendenformen &middot; Spotten, "
                  "Sync-Punkt, Render in Place &middot; freie Tastaturbefehle &middot; Medienablage mit Suche und "
                  "Vorhören auf Zielpegel &middot; Take auf eine Bildlücke dehnen &middot; Takes je Einsatz &middot; "
                  "Sitzungsvorlagen &middot; Kapitel für Podcasts"),
  ("Plugins", "AU und VST3, Insert-Plätze auf jeder Spur, jeder Gruppe, jedem AUX-Bus und dem Master &middot; "
              "Sidechain-Eingang aus einem AUX-Bus"),
  ("Transkription", "Offline und wortgenau, Sprachmodell im Programm &middot; Script-Editor mit korrigierbarem "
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
  ("Datenschutz", "Alles läuft lokal auf dem eigenen Rechner: kein Cloud-Sync, kein Upload, kein Streaming"),
  ("Technik", "Nativ in C++"),
  ("Preis", "Abo 29,99 EUR im Monat oder 299 EUR im Jahr, inkl. MwSt., monatlich kündbar &middot; sieben Tage "
            "kostenlos testen, ohne Konto und ohne E-Mail"),
  ("Version", f"{VERSION} ({MONTH_DE})"),
  ("Hersteller", "pegelWERK &ndash; Sascha Hömske, Siegburg, Deutschland"),
  ("Web", "pegelwerk.com &middot; info@pegelwerk.com"),
 ],
 "card_summary": f"Stand {MONTH_DE}, Version {VERSION}. Die DAW für Sprachproduktion mit freiem Routing über "
                 "Gruppen und AUX-Busse, Sidechain, einem vollständigen Menü Bearbeiten und Auslieferung in Stems und "
                 "Einzelspuren. Der AUTO MIX macht dem Sprecher mit dynamischen EQ-Bändern Platz, die im "
                 "Manual-Modus sichtbar bleiben. Ab macOS 14, kostenloses Update für Bestandskunden.",
}

EN = {
 "kicker": "PRESS RELEASE",
 "headline": f"voyzSESSION PRO {VERSION}: Groups, AUX buses and sidechain for voice production, delivery in stems and single tracks",
 "lead": "Version 2.1 adds free routing with groups, AUX buses and sidechain to the DAW for voice production, "
         "together with a complete Edit menu and a delivery that writes the mix, stems and single tracks in one "
         "pass. AUTO MIX uses the new routing itself: it makes room for the narrator with dynamic EQ bands that "
         "are visible and editable in manual mode.",
 "body": [
  f"<b>Siegburg, {DATE_EN}</b> &ndash; pegelWERK releases version {VERSION} of voyzSESSION PRO, the DAW for "
  "voice production. The application covers recording against picture and script, sound processing and an "
  "automatic mix that measures every voice first, all the way to the finished broadcast file. Every sound "
  "processor the work needs is included. Version 2.1 mainly extends manual mode, which sound professionals "
  "use for editing and mixing, and the delivery.",

  "Every track and every bus can now be routed freely to the master, a group or an AUX bus. Groups may feed "
  "groups, sends go to AUX buses with their own channel strip and insert slots, and the application "
  "compensates the delay of every path. Also new are VCA faders, linked tracks, MONO and DIM on the master, "
  "polarity invert, and solo and record safe. A loudness history below the tracks shows the momentary and "
  "short-term loudness of the mix against the target of the loudness profile.",

  "The input of an AUX bus can serve as a sidechain, for plugins as well as for the dynamic bands of the "
  "built-in EQ. AUTO MIX makes use of this: in the trailer and report mix styles it gives music and ambience "
  "dynamic EQ bands that only give way in the frequencies of the voice while the narrator or original sound "
  "is speaking. The music stays fuller as a result. In manual mode these bands are an ordinary EQ setting "
  "and can be changed. Anyone who adjusts the faders by ear after AUTO MIX can save the result as their own "
  "mix style.",

  "Also new is a complete Edit menu with undo history, cut, ranges across several tracks, insert and ripple "
  "delete time, snap to seconds or frames, fade shapes, spotting and render in place. Keyboard shortcuts "
  "can be assigned freely. For ADR there is a count-in with beeps and a streamer on the picture, plus a take "
  "list per cue with rating. Noise reduction is now available on every track.",

  "On export, voyzSESSION PRO can write every track on its own next to the mix, with a selectable tap from "
  "the unprocessed edit to the track output, and every group and AUX bus as a stem. Groups and buses can be "
  "placed in the MXF allocation as their own sound track, with up to 16 sound tracks and delivery profiles "
  "for ARD and ZDF among others. An export queue works through several projects in a row. For exchange with "
  "editing and mixing there is AAF export with media, a music cue sheet as CSV and PDF, reading of BWF time "
  "stamps, a search for matching field recorder channels and reconform after a changed picture edit.",

  "All processing runs on your own machine, no data is uploaded to a cloud. voyzSESSION PRO 2.1 runs on "
  "macOS 14 Sonoma or later. A Mac with Apple silicon (M1 or newer) and at least 16 GB of memory is "
  "recommended, because AUTO MIX, noise reduction and transcription run much faster there.",
 ],
 "bullets_h": f"NEW IN {VERSION}",
 "bullets": [
  "Free routing: output of every track and bus selectable, groups into groups, AUX buses with sends, delay compensation across all paths",
  "Sidechain from an AUX bus for plugins and for the dynamic bands of the built-in EQ",
  "AUTO MIX makes room for the narrator with dynamic EQ bands, visible and editable in manual mode; your own mix styles from the faders",
  "Mixer with VCA faders, linked tracks, MONO and DIM, polarity, solo and record safe, and the loudness history as a lane",
  "Edit menu with undo history, ranges across several tracks, insert time, snap, fade shapes, render in place and free keyboard shortcuts",
  "Delivery in stems and single tracks with a selectable tap, groups in the MXF allocation, export queue across several projects",
  "Exchange: AAF export with media, music cue sheet, BWF time stamps, field recorder channels, reconform",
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
              "memory, 32 GB for long projects with 4K video &middot; Intel Macs still run &middot; iPadOS as a "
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
                "software and hardware monitoring"),
  ("Editing", "Edit menu with undo history &middot; ranges across several tracks, insert and ripple delete time "
              "&middot; snap to seconds or frames &middot; fade shapes &middot; spot, sync point, render in place "
              "&middot; free keyboard shortcuts &middot; media pool with search and auditioning at target level "
              "&middot; fit a take to a picture gap &middot; takes per cue &middot; session templates &middot; "
              "podcast chapters"),
  ("Plugins", "AU and VST3, insert slots on every track, group, AUX bus and the master &middot; sidechain input "
              "from an AUX bus"),
  ("Transcription", "Offline and word-accurate, speech model built in &middot; script editor with correctable "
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
  ("Privacy", "Everything runs locally on your own machine: no cloud sync, no upload, no streaming"),
  ("Technology", "Native C++"),
  ("Price", "Subscription EUR 29.99 per month or EUR 299 per year, VAT included, cancellable monthly &middot; "
            "seven-day free trial, no account and no email"),
  ("Version", f"{VERSION} ({MONTH_EN})"),
  ("Vendor", "pegelWERK &ndash; Sascha Hömske, Siegburg, Germany"),
  ("Web", "pegelwerk.com &middot; info@pegelwerk.com"),
 ],
 "card_summary": f"As of {MONTH_EN}, version {VERSION}. The DAW for voice production with free routing through "
                 "groups and AUX buses, sidechain, a complete Edit menu and delivery in stems and single tracks. "
                 "AUTO MIX makes room for the narrator with dynamic EQ bands that stay visible in manual mode. "
                 "macOS 14 or later, free update for existing customers.",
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
