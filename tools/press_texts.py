"""Pressetexte voyzSESSION PRO -- eine Quelle fuer PDF, Textfassung, Kits und press.html.

AUFBAU (16.12.2026, Nutzer: "Wird nicht zu sehr auf die Version 2.2 eingegangen und nicht
auf die komplette App. Die ist ja fuer Redakteure in Gaenze neu"):
  portrait  Das Hauptstueck: was die App ist, fuer wen, wie man damit arbeitet.
  facts     Datenblatt, Seite 1. features = Funktionsliste, ab Seite 2.
  guide     Testleitfaden fuer Redaktionen (eigenes Material, rund 30 Minuten).
  news      "Neu in Version X", nur dieser Teil aendert sich mit jedem Release.

REGELN: keine fremden Produkte als Vergleich, keine Superlative, keine Aussage ohne
Beleg im Code oder Handbuch (tools/handbuch/). Schnittstellen-Namen sind erlaubt.
"""
VERSION  = "2.3"
DATE_DE, DATE_EN   = "19. Dezember 2026", "19 December 2026"
MONTH_DE, MONTH_EN = "Dezember 2026", "December 2026"

DE = {
 "lang": "de",
 "names": {"portrait": "Produktporträt", "facts": "Datenblatt", "guide": "Testleitfaden",
           "news": f"Neu in Version {VERSION}"},
 "contact": "<b>Pressekontakt</b> Sascha Hömske, pegelWERK &middot; info@pegelwerk.com &middot; Siegburg &middot; pegelwerk.com",
 "cleared": "Alle Texte und Bilder sind zur redaktionellen Verwendung freigegeben.",
 "about_h": "Über pegelWERK",
 "about": "pegelWERK ist ein unabhängiger Hersteller von Audio-Software aus Siegburg, gegründet von Sascha "
          "Hömske. Er arbeitet seit 30 Jahren als Toningenieur in der Fernsehindustrie. Zum Programm gehören "
          "Anwendungen für macOS, iPadOS und iPhone rund um Broadcast, Postproduktion und Sprachaufnahme.",

 # ------------------------------------------------------------ Portraet
 "portrait": {
  "kicker": "PRODUKTPORTRÄT",
  "title": "voyzSESSION PRO: die DAW für Broadcast und Podcast",
  "lead": "Aufnehmen, schneiden, mischen, ausliefern: voyzSESSION PRO bringt alle Werkzeuge für "
          "Off-Kommentar, Beitrag, Podcast und Hörbuch in einer Mac-Anwendung zusammen. Die Mischung "
          "übernimmt auf Wunsch ein AUTO MIX, der die Aufnahmen vorher analysiert.",
  "sections": [
   ("Worum es geht", [
    "Wer Sprache zum Bild, für den Hörfunk oder als Podcast produziert, braucht mehr als einen Mehrspur-Rekorder: "
    "einen Prompter, eine Bildwiedergabe, Klangbearbeitung für Stimmen, eine Mischung, die unter der Sprache "
    "Platz schafft, die richtige Lautheit und am Ende das passende Dateiformat. Meist sind das mehrere "
    "Programme und Plugins. voyzSESSION PRO fasst sie zusammen und verzichtet dafür auf alles, was mit "
    "Sprachproduktion nichts zu tun hat: MIDI, Notation und virtuelle Instrumente gibt es nicht. So bleibt "
    "die Oberfläche übersichtlich."]),
   ("Wie die Anwendung entstand", [
    "Entwickler Sascha Hömske arbeitet seit 30 Jahren als Toningenieur in der Fernsehindustrie. Aus dieser "
    "Arbeit heraus sah er den Bedarf an einer DAW, die auf Sprache spezialisiert ist, und entwickelte sie "
    "unter der Marke pegelWERK."]),
   ("Zwei Arbeitsweisen, ein Projekt", [
    "<b>Assist</b> richtet sich an Redakteure, Cutter und Sprecher ohne tontechnische Ausbildung. Sie nehmen auf, "
    "drücken AUTO MIX und exportieren. <b>Manual</b> ist die vollständige DAW für Toningenieure: Mischpult mit "
    "Gruppen, AUX-Bussen und VCA-Fadern, Automation, Sidechain, AU- und VST3-Plugins.",
    "Beide teilen sich dasselbe Projekt. Beim Wechsel zu Manual wird die automatische Mischung zum "
    "Ausgangspunkt: Pegelverläufe liegen als Linien und Automation offen, jedes Klangmodul zeigt die "
    "Werte, die der AUTO MIX gewählt hat. Alles lässt sich von Hand ändern."]),
   ("So läuft eine Produktion ab", "STEPS"),
   ("Was der AUTO MIX macht", [
    "Er arbeitet mit ungepegeltem Rohmaterial. Zuerst analysiert er jede Stimme für sich: Klangfarbe, Dynamik, "
    "S-Laute, Atmer, Klicks. Daraus stellt er Equalizer, Kompressor und De-Esser für jeden Sprecher und jeden "
    "O-Ton eigens ein und gleicht schwankende Sprachpegel aus. Musik und Atmo senkt er unter der Sprache ab.",
    "Wie die Spuren zueinander stehen, regeln die <b>Rollen</b> (Sprecher, O-Ton, Musik, Atmo, Effekt, Stadion) und "
    "die <b>Mischart</b>. Beim Beitrag führt die Stimme, beim Trailer bleibt die Musik kräftig und gibt nur in den "
    "Frequenzen nach, die der Sprecher braucht. Das Ergebnis liegt auf der Ziel-Lautheit des gewählten "
    "Profils, etwa -23 LUFS für EBU R128 oder -16 LUFS für Podcasts."]),
   ("Was sonst auffällt", "HIGHLIGHTS"),
  ],
  "steps": [
   "<b>Material laden.</b> Ein Video (MP4, MOV, MXF) oder eine ganze Sequenz aus dem Videoschnitt per AAF. Reine "
   "Audioproduktionen kommen ohne Bild aus.",
   "<b>Einsprechen.</b> Der Prompter folgt der Stimme, das Bild läuft mit. Nach einem Versprecher genügt V-PUNCH: "
   "Man spricht die letzten richtigen Worte, die Anwendung findet die Stelle und steigt dort wieder in die Aufnahme ein.",
   "<b>Schneiden.</b> In der Zeitleiste oder im Text: Der Script Editor transkribiert die Aufnahme auf dem "
   "eigenen Mac und erkennt, wer spricht. Wer dort ein Wort löscht, löscht es im Ton, und ganze Sätze lassen sich umstellen.",
   "<b>Mischen.</b> Mit AUTO MIX, von Hand oder erst automatisch und dann von Hand.",
   "<b>Ausliefern.</b> Als Audiodatei, als Video mit neuem Ton oder als MXF mit 8 oder 16 Tonspuren nach "
   "Sendernorm. Ein Podcast bekommt Kapitel, Titelbild und Folgenangaben. Dazu auf Wunsch Stems, Untertitel oder ein AAF für andere Programme.",
  ],
  "highlights": [
   "<b>Neun eigene Klangmodule:</b> Reparatur, Rauschunterdrückung, dynamischer EQ, Resonanz, De-Esser, "
   "Kompressor, De-Breath, Saturate und Hall. Eine fertige Sprachmischung braucht keine weiteren Plugins.",
   "<b>Podcast:</b> Die Anwendung teilt ein Gespräch aus einer Datei auf eine Spur je Person auf, senkt bei mehreren "
   "Mikrofonen die gerade stummen ab und schreibt beim Export Kapitel für MP3, Podcasting 2.0 und YouTube.",
   "<b>Fernvertonung:</b> Eine virtuelle Kamera und ein virtuelles Audiogerät geben Bild und Ton an "
   "Videokonferenzen weiter. Der Sprecher sitzt woanders und wird trotzdem in die Spur aufgenommen.",
   "<b>Lokale Verarbeitung:</b> Mischung, Rauschunterdrückung und Transkription rechnen auf dem eigenen Mac. Projekte "
   "werden nicht hochgeladen.",
  ],
  "box_h": "Auf einen Blick",
  "box": [("System", "macOS 14 oder neuer, empfohlen ab M1 und 16 GB"),
          ("Preis", "29,99 EUR im Monat oder 299 EUR im Jahr, inkl. MwSt."),
          ("Testen", "Vollversion, 7 Tage, ohne Konto und ohne E-Mail-Adresse"),
          ("Sprachen", "Deutsch, Englisch, Französisch, Spanisch, Italienisch, Portugiesisch"),
          ("Bezug", "pegelwerk.com")],
 },

 # ------------------------------------------------------------ Datenblatt
 "facts": {
  "kicker": "DATENBLATT",
  "title": "voyzSESSION PRO",
  "lead": "Die DAW für Broadcast und Podcast: Off-Kommentar, Beitrag, Interview, Podcast, Hörbuch.",
  "rows": [
   ("Was es ist", "Aufnahme-, Schnitt- und Mischsoftware für Sprache, mit und ohne Bild. Alle Werkzeuge von "
                  "Prompter bis Auslieferung in einer Anwendung."),
   ("Für wen", "Redakteure, Cutter, Sprecher, Podcaster und Toningenieure in Fernsehen, Hörfunk und Postproduktion"),
   ("Arbeitsweisen", "Assist mit AUTO MIX &middot; Manual als vollständige DAW &middot; jederzeit umschaltbar"),
   ("Kernfunktionen", "AUTO MIX mit Analyse jeder Stimme &middot; sprachgesteuerter Prompter &middot; V-PUNCH &middot; Schnitt im "
                      "Transkript &middot; Sprechererkennung &middot; Podcast-Export mit Kapiteln &middot; neun Klangmodule &middot; Lautheitsprofile &middot; MXF-Export nach Sendernorm &middot; Fernvertonung"),
   ("Umfang", "Bis zu 32 Spuren, dazu Gruppen und AUX-Busse &middot; AU- und VST3-Plugins"),
   ("System", "macOS 14 Sonoma oder neuer &middot; empfohlen: Apple-Prozessor (M1 oder neuer), 16 GB, für lange "
              "4K-Projekte 32 GB &middot; Intel-Macs mit AVX2 und FMA: lauffähig, rechnen aber deutlich länger"),
   ("Preis", "Abo 29,99 EUR im Monat oder 299 EUR im Jahr, jeweils inkl. MwSt."),
   ("Testversion", "Vollversion für 7 Tage, ohne Konto und ohne E-Mail-Adresse &middot; längere Testlizenz für "
                   "Redaktionen auf Anfrage"),
   ("Datenschutz", "Mischung, Rauschunterdrückung und Transkription rechnen lokal, Projekte werden nicht hochgeladen. Online "
                   "gehen Lizenz- und Update-Abfrage. Der Prompter nutzt die Spracherkennung von macOS; ist sie auf "
                   "dem Mac nicht lokal verfügbar, läuft sie über Apple."),
   ("Sprachen", "Deutsch, Englisch, Französisch, Spanisch, Italienisch, Portugiesisch"),
   ("Version", f"{VERSION}, {MONTH_DE}"),
   ("Hersteller", "pegelWERK, Sascha Hömske, Siegburg"),
   ("Web", "pegelwerk.com &middot; info@pegelwerk.com"),
  ],
  "features_h": "Funktionen im Einzelnen",
  "features": [
   ("Aufnahme", "Direkt in den Projektordner, 32 Bit Fließkomma &middot; mehrere Spuren gleichzeitig &middot; V-PUNCH für Ein- und "
                "Ausstieg per Sprache &middot; Prompter für TXT, RTF und PDF &middot; Kabinenfenster für den Monitor beim Sprecher "
                "&middot; Software- und Hardware-Monitoring &middot; Platzprüfung und Wiederherstellung unterbrochener Aufnahmen"),
   ("Bearbeitung", "Schnitt in der Zeitleiste und im Transkript &middot; Füllwörter suchen und entfernen &middot; Bereiche über mehrere Spuren "
                   "&middot; Raster und Magnet &middot; Blenden und Crossfades &middot; Takes je Einsatz &middot; Take auf eine Bildlücke dehnen &middot; "
                   "Sätze im Text umstellen &middot; Shuffle &middot; Schnitt vorhören &middot; Regionen gruppieren &middot; Wiedergabetempo 0,5- bis 3-fach &middot; "
                   "Wörter überpiepen, Stimme verfremden &middot; Medienablage mit Favoriten &middot; Undo-Verlauf &middot; freie Tastaturbefehle &middot; Sitzungsvorlagen"),
   ("AUTO MIX", "Analyse von Klangfarbe, Dynamik, S-Lauten, Atmern und Klicks &middot; Pegelziel je Rolle &middot; Mischarten Beitrag, "
                "Trailer, Doku, Sport, Podcast, Hörbuch und eigene &middot; Ergebnis als bearbeitbare Linien, Automation und Modulwerte"),
   ("Klangmodule", "Reparatur (De-Click, De-Plosive), Rauschunterdrückung, EQ mit dynamischen Bändern, Resonanz, De-Esser, Kompressor, "
                   "De-Breath, Saturate, Hall &middot; Werks- und eigene Presets &middot; Signalfolge änderbar"),
   ("Mischpult", "Gruppen, AUX-Busse, Sends, VCA-Fader &middot; Ausgang jeder Spur frei wählbar &middot; Sidechain &middot; Laufzeitausgleich &middot; "
                 "Automation in Read, Touch, Latch, Write und Trim"),
   ("Transkription", "Lokal, Sprachmodell im Programm enthalten &middot; Sprechererkennung &middot; korrigierbares Transkript &middot; Export als SRT, VTT, TXT und JSON (Podcasting 2.0)"),
   ("Lautheit", "EBU R128, ATSC A/85, ARIB TR-B32, OP-59, CST-RT-040 &middot; Podcast (-16 LUFS), YouTube (-14 LUFS), Hörbuch (-18 LUFS) "
                "&middot; Studio 0 dB ohne Lautheitsziel"),
   ("Export", "MXF mit 8 oder 16 Tonspuren und freier Belegung, Bild unverändert &middot; Profile für ARD/ZDF HDF01a, ARIB RDD9 und "
              "CST AS-10 &middot; Video mit neuem Ton &middot; WAV, AIFF, FLAC, AAC, MP3, MP2 und Opus &middot; Stems &middot; Mono &middot; Kapitel "
              "für MP3, Podcasting 2.0 und YouTube &middot; Titelbild und Folgenangaben &middot; Cart-Daten für die Sendeautomation (AES46) &middot; Warteschlange &middot; Musikmeldung (CSV, PDF)"),
   ("Austausch", "AAF-Import und -Export mit Medien &middot; Import von Hindenburg-Projekten (.nhsx) &middot; Kapitel aus MP3 und Marken aus WAV &middot; AES31-Schnittliste &middot; BWF-Zeitstempel &middot; Feldrekorder-Kanäle suchen "
                 "&middot; Anpassung an einen geänderten Bildschnitt per EDL"),
   ("Fernvertonung", "Virtuelle Kamera und virtuelles Audiogerät für Videokonferenzen &middot; eigener Cue-Weg für den Sprecher"),
   ("Steuerung", "Mackie Control (MCU), Elgato Stream Deck, OSC"),
  ],
 },

 # ------------------------------------------------------------ Testleitfaden
 "guide": {
  "kicker": "TESTLEITFADEN",
  "title": "voyzSESSION PRO in 30 Minuten testen",
  "lead": "Dieser Ablauf zeigt an eigenem Material, worauf die Anwendung ausgelegt ist: vom Video bis zur "
          "gemischten Datei. Bezeichnungen aus der Oberfläche sind fett gesetzt.",
  "prep_h": "Was Sie brauchen",
  "prep": [
   "Einen Mac mit macOS 14 oder neuer, am besten mit Apple-Prozessor. Auf Intel-Macs dauern AUTO MIX, Rauschunterdrückung und Transkription deutlich länger.",
   "Mikrofon und Kopfhörer. Über Lautsprecher gelangt der Ton des Videos in die Aufnahme.",
   "Ein kurzes Video (ein bis drei Minuten) mit Musik oder Atmo und einen passenden Sprechertext als Text- oder PDF-Datei.",
   "In macOS die Diktierfunktion einschalten (Systemeinstellungen &gt; Tastatur). Der Prompter nutzt sie zum Mitlaufen.",
  ],
  "steps_h": "Der Ablauf",
  "steps": [
   ("Testphase starten", "2 Min.",
    "Von pegelwerk.com laden, in den Ordner Programme ziehen und starten. Dem Lizenzvertrag zustimmen und "
    "<b>Testphase starten</b> klicken. Zugriff auf Mikrofon und Spracherkennung erlauben. Unter <b>A/V...</b> Ein- und Ausgang wählen."),
   ("Projekt und Video", "3 Min.",
    "<b>DATEI &gt; Speichern...</b> (Cmd+S) legt den Projektordner an, in den aufgenommen wird. Dann <b>VIDEO LADEN</b>. "
    "Wichtig für später: Im Kopf der Videoton-Spur die Rolle wählen, zum Beispiel <b>Musik</b>. Ohne Rolle "
    "lässt der AUTO MIX die Spur unverändert."),
   ("Einsprechen", "5 Min.",
    "Im Prompter <b>SKRIPT LADEN</b>. Die Sprecherspur mit <b>R</b> scharf schalten und <b>REC</b> drücken. Nach vier "
    "Sekunden Vorlauf beginnt die Aufnahme, der Text läuft mit der Stimme mit. Sprechen Sie ruhig mal lauter, mal "
    "leiser: Das gleicht der AUTO MIX aus."),
   ("Versprecher korrigieren", "5 Min.",
    "<b>SKRIPT</b> blendet den Script Editor ein, die Aufnahme wird transkribiert. Wörter markieren und mit Entf löschen "
    "schneidet sie im Ton heraus. Danach <b>V-PUNCH</b> drücken und die letzten richtigen Worte vor einer Stelle "
    "sprechen: Die Anwendung findet sie, spielt den Vorlauf und nimmt ab dort neu auf."),
   ("AUTO MIX", "5 Min.",
    "Vorher einmal anhören. Dann neben <b>AUTO MIX</b> die Mischart wählen, zum Beispiel <b>BEITRAG</b>, und "
    "<b>AUTO MIX</b> drücken. Anschließend <b>TRAILER</b> wählen und noch einmal rechnen: "
    "Der Unterschied liegt darin, wie viel Raum die Musik unter der Stimme behält."),
   ("Nachsehen, was passiert ist", "5 Min.",
    "<b>MIXER</b> öffnen und mit Rechtsklick auf <b>EQ</b> oder <b>CMP</b> das Modul ansehen: Es zeigt die Werte, "
    "mit denen gerechnet wurde. <b>Im Manual bearbeiten</b> gibt sie frei. Ab hier steht das volle Mischpult mit Plugins und "
    "Automation bereit, die Mischung bleibt dabei erhalten."),
   ("Ausliefern", "5 Min.",
    "<b>EXPORT</b> zeigt alle Ziele in einem Fenster: Mischung, Stimme einzeln, Video mit neuem Ton. MXF steht zur Wahl, "
    "wenn das geladene Video ein MXF ist. Im Manual-Modus den Haken zum Normalisieren setzen, wenn die Datei auf die Ziel-Lautheit soll."),
  ],
  "more_h": "Wenn mehr Zeit ist",
  "more": [
   "Eine Sequenz aus dem Videoschnitt über <b>Ablage &gt; AAF importieren...</b> holen. Die Anwendung schlägt für jede Spur eine Rolle vor.",
   "Die Rauschunterdrückung (<b>NR</b>) an einer verrauschten Aufnahme ausprobieren. Sie ist ab Werk aus und lässt sich während der Wiedergabe einstellen.",
   "Mehrere Sprecher auf eigenen Spuren aufnehmen. Jede Stimme bekommt ihre eigene Einstellung.",
  ],
  "limits_h": "Was voyzSESSION PRO nicht ist",
  "limits": [
   "Kein Programm für Musikproduktion: kein MIDI, keine virtuellen Instrumente, keine Notation.",
   "Nur für den Mac. Für das iPad gibt es eine eigene App mit kleinerem Umfang, eine Windows-Fassung gibt es nicht.",
   "Nur im Abo erhältlich, derzeit nicht als Einmalkauf.",
   "Die Wortzeiten im Script Editor dienen der Orientierung. Sehr enge Schnitte sollte man nachhören.",
  ],
  "faq_h": "Häufige Fragen",
  "faq": [
   ("Verlässt Material den Rechner?", "Nein, Projekte und Aufnahmen werden nicht hochgeladen. Online gehen Lizenz- und "
    "Update-Abfrage. Eine Ausnahme kann das Mitlaufen des Prompters sein: Es nutzt die Spracherkennung von macOS, die "
    "über Apple läuft, wenn sie auf dem Mac nicht lokal verfügbar ist."),
   ("Steckt künstliche Intelligenz darin?", "Rauschunterdrückung und Transkription arbeiten mit neuronalen Netzen, die lokal auf dem "
    "Mac rechnen. Stimmen werden nicht künstlich erzeugt."),
   ("Was geschieht nach der Testphase?", "Projekte lassen sich weiter öffnen, abspielen und aufnehmen. Speichern und Export "
    "sind gesperrt, bis eine Lizenz vorliegt."),
   ("Reichen sieben Tage nicht?", "Redaktionen bekommen eine längere Testlizenz. Eine kurze Mail an info@pegelwerk.com genügt, "
    "auch bei Fragen während des Tests."),
   ("Gibt es ein Handbuch?", "Ja, in der Anwendung (Cmd+Umschalt+/) und online unter pegelwerk.com/voyzsession-handbuch/."),
  ],
 },

 # ------------------------------------------------------------ Neu in 2.3
 "news": {
  "kicker": "NEUE VERSION",
  "title": f"Neu in voyzSESSION PRO {VERSION}",
  "lead": f"Siegburg, {DATE_DE}. Version {VERSION} richtet sich an alle, die Gespräche schneiden: mit "
          "Sprechererkennung, Umstellen von Sätzen im Text und einem erweiterten Podcast-Export.",
  "bullets": [
   "<b>Sprechererkennung:</b> Die Anwendung erkennt, wer spricht, schreibt die Namen ins Transkript und legt auf Wunsch jede Person auf eine eigene Spur.",
   "<b>Textschnitt:</b> Ganze Sätze lassen sich im Transkript umstellen, der Ton wandert mit. Das neue Sprachmodell hält mehr Füllwörter fest, auch O-Töne erscheinen als Text.",
   "<b>Podcast:</b> Neue Podcasts starten mit vier Spuren und -16 LUFS, Kapitel stehen in der Zeitleiste. Export mit Kapiteln für MP3, Podcasting 2.0 und YouTube, Mischung in Mono, Text mit Sprechernamen und Zeitmarken.",
   "<b>Schnitt und Abhören:</b> Shuffle-Modus, Vorhören eines Schnitts, Gruppen von Regionen, Wiedergabetempo von 0,5- bis 3-fach bei gleicher Tonhöhe.",
   "<b>Import:</b> Hindenburg-Projekte (.nhsx) mit Schnitt, Text und Sprechern, Pegel auf Wunsch, ohne Effekte. Kapitel aus MP3 und Marken aus WAV bleiben erhalten.",
   "<b>Hörfunk:</b> Cart-Daten in der WAV der Mischung, mit Cut-ID, Sendezeitraum und Zeitmarken für die Sendeautomation (AES46).",
   "<b>Überpiepen und Verfremden:</b> Bestimmte Wörter finden und überpiepen, eine Stimme verfremden. Die Originalaufnahme bleibt erhalten.",
  ],
  "avail_h": "Verfügbarkeit",
  "avail": "Ab sofort auf pegelwerk.com, für Bestandskunden kostenlos. Das Abo kostet 29,99 EUR im Monat oder 299 EUR im "
           "Jahr, jeweils inklusive Mehrwertsteuer.",
  "what_h": "Was ist voyzSESSION PRO?",
  "what": "Eine DAW für Broadcast und Podcast auf dem Mac. Sie vereint Aufnahme gegen Bild und Skript, Schnitt in Zeitleiste "
          "und Transkript, Klangbearbeitung, einen AUTO MIX mit Analyse jeder Stimme und den Export bis zum sendefertigen MXF. "
          "Ausführlich beschreibt sie das Produktporträt.",
 },

 "card_h": "voyzSESSION PRO: die DAW für Broadcast und Podcast",
 "card_p": "Aufnehmen, schneiden, mischen und ausliefern in einer Mac-Anwendung. Das Produktporträt erklärt, für wen sie "
           f"gedacht ist und wie eine Produktion abläuft. Aktuell ist Version {VERSION} vom {DATE_DE}.",
}

EN = {
 "lang": "en",
 "names": {"portrait": "Product portrait", "facts": "Fact sheet", "guide": "Reviewer's guide",
           "news": f"New in version {VERSION}"},
 "contact": "<b>Press contact</b> Sascha Hömske, pegelWERK &middot; info@pegelwerk.com &middot; Siegburg, Germany &middot; pegelwerk.com",
 "cleared": "All texts and images are cleared for editorial use.",
 "about_h": "About pegelWERK",
 "about": "pegelWERK is an independent audio software company based in Siegburg, Germany, founded by Sascha Hömske, who has "
          "worked as a sound engineer in television for 30 years. The range covers applications for macOS, iPadOS and "
          "iPhone around broadcast, post production and voice recording.",

 "portrait": {
  "kicker": "PRODUCT PORTRAIT",
  "title": "voyzSESSION PRO: the DAW for broadcast and podcast",
  "lead": "Record, edit, mix, deliver: voyzSESSION PRO brings all the tools for voice-over, reports, podcasts and "
          "audiobooks together in one Mac application. If you like, an AUTO MIX that analyses the recordings first "
          "takes care of the mix.",
  "sections": [
   ("What it is about", [
    "Producing speech for picture, radio or podcast takes more than a multitrack recorder: a prompter, video playback, sound "
    "processing for voices, a mix that makes room for speech, the right loudness and, at the end, the right file "
    "format. Usually that means several programs and plugins. voyzSESSION PRO combines them and leaves out "
    "everything that has nothing to do with voice production: there is no MIDI, no notation and there are no virtual "
    "instruments. That keeps the interface clear."]),
   ("How it came about", [
    "Developer Sascha Hömske has worked as a sound engineer in television for 30 years. In that work he saw the need "
    "for a DAW that specialises in speech, and developed it under the pegelWERK brand."]),
   ("Two ways of working, one project", [
    "<b>Assist</b> is for journalists, video editors and narrators without training in audio. They record, press AUTO MIX "
    "and export. <b>Manual</b> is the complete DAW for sound engineers: a mixer with groups, AUX buses and VCA faders, "
    "automation, sidechain, AU and VST3 plugins.",
    "Both share the same project. On switching to Manual, the automatic mix becomes the starting point: level rides are "
    "visible as lines and automation, and every sound module shows the values AUTO MIX has chosen. Everything can be "
    "changed by hand."]),
   ("How a production runs", "STEPS"),
   ("What AUTO MIX does", [
    "It works with raw, unlevelled material. First it analyses each voice on its own: timbre, dynamics, sibilance, "
    "breaths, clicks. From that it sets EQ, compressor and de-esser separately for each narrator and each piece of "
    "production sound and evens out fluctuating speech levels. It lowers music and ambience under speech.",
    "How the tracks relate to each other is governed by <b>roles</b> (voice, production sound, music, ambience, effect, "
    "stadium) and the <b>mix style</b>. In a report the voice leads; in a trailer the music stays strong and only gives "
    "way in the frequencies the voice needs. The result sits at the target loudness of the selected profile, for "
    "example -23 LUFS for EBU R128 or -16 LUFS for podcasts."]),
   ("What else stands out", "HIGHLIGHTS"),
  ],
  "steps": [
   "<b>Load material.</b> A video (MP4, MOV, MXF) or a whole sequence from the video editor via AAF. Audio-only "
   "productions work without picture.",
   "<b>Record the voice.</b> The prompter follows the voice while the picture runs along. After a slip, V-PUNCH is enough: "
   "speak the last correct words, and the application finds the spot and drops back into recording there.",
   "<b>Edit.</b> In the timeline or in the text: the Script Editor transcribes the recording on your own Mac and "
   "recognises who is speaking. Delete a word there and it is gone from the audio; whole sentences can be rearranged.",
   "<b>Mix.</b> With AUTO MIX, by hand, or automatically first and then by hand.",
   "<b>Deliver.</b> As an audio file, as video with new sound or as MXF with 8 or 16 sound tracks to broadcast "
   "standards. A podcast gets chapters, cover art and episode details. Stems, subtitles or an AAF for other programs are available too.",
  ],
  "highlights": [
   "<b>Nine built-in sound modules:</b> repair, noise reduction, EQ with dynamic bands, resonance, de-esser, compressor, "
   "de-breath, saturate and reverb. A finished voice mix needs no further plugins.",
   "<b>Podcast:</b> the application splits a conversation from a single file into one track per person, lowers the "
   "microphones nobody is speaking into, and writes chapters for MP3, Podcasting 2.0 and YouTube on export.",
   "<b>Remote recording:</b> a virtual camera and a virtual audio device pass picture and sound to video calls. The "
   "narrator is somewhere else and is still recorded onto the track.",
   "<b>Local processing:</b> mixing, noise reduction and transcription run on your own Mac. Projects are not uploaded.",
  ],
  "box_h": "At a glance",
  "box": [("System", "macOS 14 or later, M1 or newer and 16 GB recommended"),
          ("Price", "EUR 29.99 per month or EUR 299 per year, incl. VAT"),
          ("Trial", "Full version, 7 days, no account and no e-mail address"),
          ("Languages", "German, English, French, Spanish, Italian, Portuguese"),
          ("Available at", "pegelwerk.com")],
 },

 "facts": {
  "kicker": "FACT SHEET",
  "title": "voyzSESSION PRO",
  "lead": "The DAW for broadcast and podcast: voice-over, reports, interviews, podcasts, audiobooks.",
  "rows": [
   ("What it is", "Recording, editing and mixing software for speech, with or without picture. All tools from prompter to "
                  "delivery in one application."),
   ("Who it is for", "Journalists, video editors, narrators, podcasters and sound engineers in television, radio and post production"),
   ("Ways of working", "Assist with AUTO MIX &middot; Manual as a complete DAW &middot; switch at any time"),
   ("Key features", "AUTO MIX that analyses every voice &middot; voice-following prompter &middot; V-PUNCH &middot; editing in the transcript &middot; speaker detection &middot; podcast export with chapters &middot; "
                    "nine sound modules &middot; loudness profiles &middot; MXF export to broadcast standards &middot; remote recording"),
   ("Scale", "Up to 32 tracks, plus groups and AUX buses &middot; AU and VST3 plugins"),
   ("System", "macOS 14 Sonoma or later &middot; recommended: Apple silicon (M1 or newer), 16 GB, 32 GB for long 4K projects &middot; "
              "Intel Macs with AVX2 and FMA: supported, but processing takes considerably longer"),
   ("Price", "Subscription EUR 29.99 per month or EUR 299 per year, VAT included"),
   ("Trial", "Full version for 7 days, no account and no e-mail address &middot; longer test licence for editorial teams on request"),
   ("Privacy", "Mixing, noise reduction and transcription run locally, projects are not uploaded. The licence and update "
               "checks go online. The prompter uses macOS speech recognition; where that is not available on the Mac "
               "itself, it runs via Apple."),
   ("Languages", "German, English, French, Spanish, Italian, Portuguese"),
   ("Version", f"{VERSION}, {MONTH_EN}"),
   ("Maker", "pegelWERK, Sascha Hömske, Siegburg, Germany"),
   ("Web", "pegelwerk.com &middot; info@pegelwerk.com"),
  ],
  "features_h": "Features in detail",
  "features": [
   ("Recording", "Straight into the project folder, 32-bit float &middot; several tracks at once &middot; V-PUNCH for punching in and out by "
                 "voice &middot; prompter for TXT, RTF and PDF &middot; booth window for the narrator's monitor &middot; software and hardware "
                 "monitoring &middot; disk space check and recovery of interrupted recordings"),
   ("Editing", "In the timeline and in the transcript &middot; find and remove filler words &middot; ranges across several tracks &middot; grid and magnet "
               "&middot; fades and crossfades &middot; takes per cue &middot; fit a take to a picture gap &middot; rearrange sentences in the text &middot; shuffle &middot; cut preview &middot; region groups &middot; playback speed 0.5x to 3x "
               "&middot; beep words, disguise a voice &middot; media bin with favourites &middot; undo history &middot; free "
               "keyboard shortcuts &middot; session templates"),
   ("AUTO MIX", "Analysis of timbre, dynamics, sibilance, breaths and clicks &middot; level target per role &middot; mix styles report, trailer, "
                "documentary, sports, podcast, audiobook and your own &middot; result as editable lines, automation and module values"),
   ("Sound modules", "Repair (de-click, de-plosive), noise reduction, EQ with dynamic bands, resonance, de-esser, compressor, "
                     "de-breath, saturate, reverb &middot; factory and user presets &middot; signal order can be changed"),
   ("Mixer", "Groups, AUX buses, sends, VCA faders &middot; output of every track freely selectable &middot; sidechain &middot; delay compensation &middot; "
             "automation in read, touch, latch, write and trim"),
   ("Transcription", "Local, speech model included &middot; speaker detection &middot; correctable transcript &middot; export as SRT, VTT, TXT and JSON (Podcasting 2.0)"),
   ("Loudness", "EBU R128, ATSC A/85, ARIB TR-B32, OP-59, CST-RT-040 &middot; podcast (-16 LUFS), YouTube (-14 LUFS), audiobook (-18 LUFS) "
                "&middot; studio 0 dB without a loudness target"),
   ("Export", "MXF with 8 or 16 sound tracks and free allocation, picture unchanged &middot; profiles for ARD/ZDF HDF01a, ARIB RDD9 and "
              "CST AS-10 &middot; video with new sound &middot; WAV, AIFF, FLAC, AAC, MP3, MP2 and Opus &middot; stems &middot; mono &middot; chapters for MP3, Podcasting 2.0 and YouTube &middot; cover art and episode details &middot; cart data for radio automation (AES46) &middot; "
              "queue &middot; music cue sheet (CSV, PDF)"),
   ("Exchange", "AAF import and export with media &middot; import of Hindenburg projects (.nhsx) &middot; chapters from MP3 and markers from WAV &middot; AES31 edit list &middot; BWF time stamps &middot; find field recorder channels &middot; "
                "conform to a changed picture edit via EDL"),
   ("Remote", "Virtual camera and virtual audio device for video calls &middot; separate cue feed for the narrator"),
   ("Control", "Mackie Control (MCU), Elgato Stream Deck, OSC"),
  ],
 },

 "guide": {
  "kicker": "REVIEWER'S GUIDE",
  "title": "Testing voyzSESSION PRO in 30 minutes",
  "lead": "Using your own material, this walk-through shows what the application is built for: from video to finished "
          "mix. Names from the interface are set in bold.",
  "prep_h": "What you need",
  "prep": [
   "A Mac with macOS 14 or later, ideally with Apple silicon. On Intel Macs, AUTO MIX, noise reduction and transcription take considerably longer.",
   "A microphone and headphones. With speakers, the sound of the video ends up in the recording.",
   "A short video (one to three minutes) with music or ambience, and a matching script as a text or PDF file.",
   "Dictation switched on in macOS (System Settings &gt; Keyboard). The prompter uses it to follow your voice.",
  ],
  "steps_h": "The walk-through",
  "steps": [
   ("Start the trial", "2 min",
    "Download from pegelwerk.com, drag to the Applications folder and launch. Accept the licence agreement and click "
    "<b>Start trial</b>. Allow access to the microphone and speech recognition. Choose input and output under <b>A/V...</b>."),
   ("Project and video", "3 min",
    "<b>FILE &gt; Save...</b> (Cmd+S) creates the project folder that recordings go into. Then <b>OPEN VIDEO</b>. Important for "
    "later: choose a role in the header of the video sound track, for example <b>Music</b>. Without a role, AUTO MIX leaves "
    "the track unchanged."),
   ("Record the voice", "5 min",
    "In the prompter, <b>LOAD SCRIPT</b>. Arm the voice track with <b>R</b> and press <b>REC</b>. Recording starts after four "
    "seconds of pre-roll, and the text follows your voice. Feel free to speak louder and softer: AUTO MIX evens that out."),
   ("Fix a slip", "5 min",
    "<b>SCRIPT</b> shows the Script Editor and the recording is transcribed. Select words and press Delete to cut them out of "
    "the audio. Then press <b>V-PUNCH</b> and speak the last correct words before a spot: the application finds it, plays the "
    "pre-roll and records anew from there."),
   ("AUTO MIX", "5 min",
    "Listen once beforehand. Then choose the mix style next to <b>AUTO MIX</b>, for example <b>REPORT</b>, and press "
    "<b>AUTO MIX</b>. Now choose <b>TRAILER</b> and run it again: the difference lies in how much room the music keeps "
    "under the voice."),
   ("See what happened", "5 min",
    "Open the <b>MIXER</b> and right-click <b>EQ</b> or <b>CMP</b> to view the module: it shows the values that were used. "
    "<b>Edit in Manual</b> unlocks them. From here the full mixer with plugins and automation is available, and the mix is kept."),
   ("Deliver", "5 min",
    "<b>EXPORT</b> shows all destinations in one window: mix, separate voice, video with new sound. MXF is available when the "
    "loaded video is an MXF. In Manual mode, tick the normalisation box if the file should sit at the target loudness."),
  ],
  "more_h": "If you have more time",
  "more": [
   "Bring in a sequence from your video editor with <b>File &gt; Import AAF...</b>. The application suggests a role for each track.",
   "Try noise reduction (<b>NR</b>) on a noisy recording. It is off by default and can be adjusted during playback.",
   "Record several narrators on their own tracks. Each voice gets its own settings.",
  ],
  "limits_h": "What voyzSESSION PRO is not",
  "limits": [
   "Not a program for music production: no MIDI, no virtual instruments, no notation.",
   "Mac only. There is a separate iPad app with a smaller feature set; there is no Windows version.",
   "Available by subscription only, currently not as a one-time purchase.",
   "Word timings in the Script Editor are for orientation. Check very tight edits by ear.",
  ],
  "faq_h": "Frequently asked questions",
  "faq": [
   ("Does material leave the computer?", "No, projects and recordings are not uploaded. The licence and update checks go online. "
    "One possible exception is the prompter following your voice: it uses macOS speech recognition, which runs via Apple where "
    "it is not available on the Mac itself."),
   ("Is there artificial intelligence in it?", "Noise reduction and transcription use neural networks that run locally on the Mac. "
    "Voices are not generated artificially."),
   ("What happens after the trial?", "Projects can still be opened and played, and you can still record. Saving and export are "
    "locked until there is a licence."),
   ("Seven days not enough?", "Editorial teams get a longer test licence. A short e-mail to info@pegelwerk.com is enough, also "
    "for questions during the test."),
   ("Is there a manual?", "Yes, in the application (Cmd+Shift+/) and online at pegelwerk.com/voyzsession-handbuch-en/."),
  ],
 },

 "news": {
  "kicker": "NEW VERSION",
  "title": f"New in voyzSESSION PRO {VERSION}",
  "lead": f"Siegburg, {DATE_EN}. Version {VERSION} is for everyone who edits conversations: with speaker "
          "detection, rearranging sentences in the text and an extended podcast export.",
  "bullets": [
   "<b>Speaker detection:</b> the application recognises who is speaking, writes the names into the transcript and, on request, puts each person on a separate track.",
   "<b>Text editing:</b> whole sentences can be rearranged in the transcript, and the audio moves along. The new speech model captures more filler words, and production sound appears as text too.",
   "<b>Podcast:</b> new podcasts start with four tracks and -16 LUFS, and chapters appear in the timeline. Export with chapters for MP3, Podcasting 2.0 and YouTube, a mono mix, and text with speaker names and time marks.",
   "<b>Editing and listening:</b> shuffle mode, cut preview, groups of regions, playback speed from 0.5x to 3x at the same pitch.",
   "<b>Import:</b> Hindenburg projects (.nhsx) with edits, text and speakers, levels on request, without effects. Chapters from MP3 and markers from WAV are kept.",
   "<b>Radio:</b> cart data in the WAV file of the mix, with cut ID, air dates and timers for radio automation (AES46).",
   "<b>Beep and disguise:</b> find and beep out specific words, disguise a voice. The original recording is kept.",
  ],
  "avail_h": "Availability",
  "avail": "Available now at pegelwerk.com, free for existing customers. The subscription costs EUR 29.99 per month or EUR 299 "
           "per year, VAT included.",
  "what_h": "What is voyzSESSION PRO?",
  "what": "A DAW for broadcast and podcast on the Mac. It combines recording against picture and script, editing in timeline and "
          "transcript, sound processing, an AUTO MIX that analyses every voice, and export up to broadcast-ready MXF. The "
          "product portrait describes it in detail.",
 },

 "card_h": "voyzSESSION PRO: the DAW for broadcast and podcast",
 "card_p": "Record, edit, mix and deliver in one Mac application. The product portrait explains who it is for and how a "
           f"production runs. The current version is {VERSION} of {DATE_EN}.",
}
