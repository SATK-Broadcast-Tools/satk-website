## 1 Einführung

voyzSESSION PRO ist eine Aufnahme- und Mischsoftware (DAW) für Sprachproduktionen: Voice-over und Off-Kommentar zum Bild, Synchron, Radiobeiträge, Podcasts und Hörbücher.

Bei Produktionen zum Bild laden Sie ein Video, nehmen den Text synchron dazu auf {{und exportieren die fertige Mischung als Audiodatei oder direkt im Video bzw. im MXF.}{und exportieren die fertige Mischung als Audiodatei oder direkt im Video.}} Reine Audioproduktionen wie Podcast, Hörbuch oder Radiobeitrag kommen ohne Video aus. Dafür gibt es den Skript-Editor, Lautheitsprofile für Radio, Podcast und Hörbuch sowie {{Exportformate wie MP2, MP3, FLAC und Opus.}{Exportformate wie WAV, AAC und FLAC. Ein Projekt, das Sie auf dem iPad begonnen haben, übergeben Sie auf Wunsch an voyzSESSION PRO auf dem Mac ([Abschnitt 15.9](#k15-9)).}}

### 1.1 Assist-Modus und Manual-Modus

|                   | Assist-Modus                                               | Manual-Modus                                        |
|-------------------|------------------------------------------------------------|-----------------------------------------------------|
| Gedacht für       | Sprecher, Redakteure und Cutter ohne Tontechnik-Kenntnisse | Tonmeister und Toningenieure                        |
| Wer mischt        | Die Automatik (AUTO MIX)                                   | Sie selbst, mit dem vollen Funktionsumfang einer professionellen DAW             |
| Typischer Einsatz | Aufnahme und schnelle Lieferung                            | Schnitt und Feinmischung                            |
| Ergebnis          | Mischung nach der gewählten Lautheitsnorm per Knopfdruck   | {{Volle Kontrolle über Regler, Plugins und Automation}{Volle Kontrolle über Regler, Klangmodule und Automation}} |

Was der AUTO MIX im Assist-Modus berechnet, übernimmt der Manual-Modus als Ausgangspunkt. Aufnehmen können Sie in beiden Modi.

### 1.2 Systemvoraussetzungen

{{|                 | Empfohlen                                        | Mindestens                                    |
|-----------------|--------------------------------------------------|-----------------------------------------------|
| Mac             | Apple-Prozessor (M1 oder neuer)                  | Intel-Mac mit AVX2 und FMA (lauffähig, nicht empfohlen)   |
| Betriebssystem  | macOS 14 Sonoma oder neuer                       | macOS 14 Sonoma                               |
| Arbeitsspeicher | 32 GB bei Projekten über 30 Minuten mit 4K-Video | 16 GB                                         |
| Speicherplatz   | SSD                                              | 5 GB frei, dazu Platz für das Projektmaterial |
| Audio           | Audio-Interface mit Mikrofon und Kopfhörer       | Eingebautes Mikrofon oder USB-Mikrofon        |

Auf Intel-Macs und bei weniger als 16 GB Arbeitsspeicher zeigt die App beim ersten Start einmalig einen Hinweis zur Hardware. Der Audiotreiber für die Fernvertonung braucht macOS 13, die virtuelle Kamera macOS 12.3. Beides ist mit macOS 14 erfüllt. Auf Intel-Macs braucht die App einen Prozessor mit AVX2 und FMA. Das haben alle Intel-Macs, für die Apple macOS 14 anbietet; auf anderen Prozessoren startet sie mit einem Hinweis nicht. Die Transkription im Skript-Editor dauert auf Intel-Macs deutlich länger als auf Macs mit Apple-Prozessor.

}{|                | Empfohlen                                  | Mindestens                               |
|----------------|--------------------------------------------|------------------------------------------|
| iPad           | iPad mit M-Prozessor                       | jedes iPad, auf dem iPadOS 26 läuft      |
| Betriebssystem | iPadOS 26 oder neuer                       | iPadOS 26                                |
| Speicherplatz  | 5 GB frei                                  | Platz für das Projektmaterial, dazu etwa 720 MB für das Sprachmodell |
| Audio          | Audio-Interface mit Mikrofon und Kopfhörer | Eingebautes Mikrofon oder USB-Mikrofon   |

Das Sprachmodell braucht nur, wer transkribiert ([Abschnitt 5.2](#k5-2)). Die App läuft im Vollbild und im Querformat. Erlaubt Ihr iPadOS ein kleineres Fenster, wird die ganze Oberfläche mit verkleinert.

}}{{### 1.3 Installation

1.  Laden Sie die aktuelle Fassung (`voyzsession-<Version>.dmg`) von pegelwerk.com herunter.
2.  Öffnen Sie die DMG und ziehen Sie voyzSESSION PRO in den Ordner Programme. Die virtuelle Kamera funktioniert nur, wenn die App dort liegt.
3.  Starten Sie die App. macOS fragt nach dem Zugriff auf das Mikrofon. Erlauben Sie ihn, sonst ist keine Aufnahme möglich.
4.  Beim ersten Öffnen des Prompters fragt macOS nach der Spracherkennung. Erlauben Sie auch diese, damit der Text Ihrer Stimme folgen kann.

Neue Versionen meldet die App mit dem Schild UPDATE in der Kopfleiste.

}{### 1.3 Installation

1.  Laden Sie voyzSESSION PRO im App Store.
2.  Öffnen Sie die App. iPadOS fragt nach dem Zugriff auf das Mikrofon. Erlauben Sie ihn, sonst ist keine Aufnahme möglich.
3.  Beim ersten Öffnen des Prompters fragt iPadOS nach der Spracherkennung. Erlauben Sie auch diese, damit der Text Ihrer Stimme folgen kann.

Neue Versionen kommen über den App Store.

}}{{### 1.4 Lizenz und Testphase

Beim ersten Start öffnet sich das Fenster „voyzSESSION PRO - Lizenz“. Es zeigt zwei Wege nebeneinander: links **7 Tage kostenlos testen**, rechts **Schon eine Lizenz?** für die Anmeldung. Darunter steht der Haken zum Lizenzvertrag. Über **Lizenz...** im App-Menü oder über das Lizenzschild in der Kopfleiste öffnen Sie es jederzeit wieder.

Setzen Sie zuerst den Haken **Ich stimme dem Lizenzvertrag zu**. Ohne ihn starten weder die Testphase noch die Anmeldung; die App markiert dann die Zeile mit dem Haken. **Lizenzvertrag lesen** zeigt den Vertrag in der App; später finden Sie ihn unter **Lizenzvertrag...** im App-Menü. Nach der Zustimmung verschwindet der Haken; das Fenster nennt dann die angenommene Fassung des Vertrags.

**Testphase:** **Testphase starten** schaltet alle Funktionen 7 Tage lang frei, ohne E-Mail-Adresse und einmal je Mac. Eine Adresse für Neuigkeiten ist freiwillig und braucht einen eigenen Haken. Ein Schild in der Kopfleiste zeigt die verbleibenden Tage.

**Anmelden** nach dem Kauf, ohne Passwort:

1.  Geben Sie die E-Mail-Adresse Ihres Kaufs ein und klicken Sie auf **Code senden**.
2.  Geben Sie den 6-stelligen Code aus der E-Mail ein und klicken Sie auf **Anmelden**. Sie können stattdessen auch auf den Link in der E-Mail klicken.

Haben Sie einen Lizenzschlüssel, klicken Sie beim ersten Start unter **Schon eine Lizenz?** auf **Oder Lizenzschlüssel aus der Kaufmail einfügen...** (der Link in der Kaufmail öffnet das Feld von selbst), fügen Sie ihn unter **Lizenzschlüssel** ein oder ziehen Sie die Datei `license.lic` auf das Fenster, und klicken Sie auf **Aktivieren**.

Der Mac prüft die Lizenz automatisch online und braucht dafür mindestens alle 90 Tage einmal eine Internetverbindung. Bei einem Abo muss er außerdem nach jeder Verlängerung einmal online sein, beim Monatsabo also etwa einmal im Monat; ohne Verbindung läuft die App noch drei Tage weiter, danach ist nur der Export gesperrt. Aufnehmen, Schneiden und Mischen brauchen kein Internet. **Online prüfen** stößt die Prüfung sofort an. **Diesen Mac abmelden** gibt die Lizenz für einen anderen Mac frei. Dafür braucht der Mac eine Internetverbindung; ist der Lizenzserver nicht erreichbar, bleibt der Mac angemeldet. **Lizenz kaufen** führt zum Shop; bei einem Abo heißt der Knopf **Abo verwalten**.

**Mac ohne Internet:** Mit einer Dauerlizenz oder einem Jahresabo schalten Sie einen Mac frei, der nie am Netz hängt.

1.  Klicken Sie im Lizenzfenster auf **Ohne Internet freischalten...** und dann auf **Anfragedatei sichern...**.
2.  Übertragen Sie die Datei auf einen Rechner mit Internet, öffnen Sie [pegelwerk.com/offline](https://pegelwerk.com/offline), wählen Sie die Datei aus und bestätigen Sie mit dem Code, den Sie per E-Mail bekommen. Sichern Sie dann die Lizenzdatei.
3.  Öffnen Sie die Lizenzdatei auf dem Mac ohne Internet mit **Lizenzdatei öffnen...**, oder ziehen Sie sie auf das Lizenzfenster.

Bei einer Dauerlizenz läuft die Lizenzdatei nicht ab. Beim Jahresabo gilt sie bis zum Ende der bezahlten Laufzeit; holen Sie nach jeder Verlängerung auf demselben Weg eine neue, die App erinnert Sie daran. Mit **Diesen Mac freigeben...** wird die Lizenz für einen anderen Mac frei: Ohne Internet sichert die App dabei eine Freigabedatei, die Sie auf derselben Webseite hochladen. Das Monatsabo und die Testphase brauchen Internet.

Nach Ablauf der Testphase öffnet die App weiter Projekte, spielt ab und nimmt auf; Speichern und Export sind gesperrt, bis Sie sich anmelden oder eine Lizenz aktivieren. Dasselbe gilt, wenn der Mac die Lizenz nicht rechtzeitig online prüfen konnte. Ist ein Abo abgelaufen, ist nur der Export gesperrt, Speichern geht weiter. Die Wiederherstellungs-Kopie läuft in jedem Fall weiter, Ihre Arbeit geht nicht verloren.

}{### 1.4 Abo und kostenlose Funktionen

Aufnehmen und schneiden können Sie ohne Abo, ohne zeitliche Grenze. Für die Mischung und ihren Export brauchen Sie ein Abo.

| Ohne Abo | Mit Abo |
|----------|---------|
| Aufnehmen, auch mehrspurig und mit Interface | **AUTO MIX** |
| Video laden, Prompter | **MIXER** mit allen Klangmodulen, auch der Rauschunterdrückung |
| Abspielen und Abhören | Export der Mischung als Audiodatei oder Video |
| Alle Schnittfunktionen, auch der Skript-Editor mit Transkription | Export von Stems und bearbeiteten Spuren |
| Geschnittene Spuren und einzelne Regionen als Datei, ohne Klangbearbeitung | |
| Übergabe des Projekts an den Mac | |

Die Tasten **AUTO MIX**, **MIXER** und **EXPORT** sind immer zu sehen. Ohne Abo öffnet sich die Seite **Abo**, danach läuft weiter, was Sie angetippt haben. Dort wählen Sie ein Jahres- oder ein Monatsabo. Bezahlt wird über Ihren Apple-Account. Bietet der App Store eine Probezeit an, steht sie auf dieser Seite.

- **Ohne Abo exportieren:** Tippen Sie auf **EXPORT** und dann auf **Geschnittene Spuren ohne Bearbeitung exportieren**. Sie bekommen je Spur eine WAV-Datei mit Ihren Schnitten, Blenden und Ihrer Clip-Gain-Korrektur.
- **Abo verwalten:** Einstellungen \> **Abo...** zeigt den Stand Ihres Abos und führt zur Verwaltung. **Käufe wiederherstellen** holt ein vorhandenes Abo auf ein neues iPad.
- **Endet das Abo,** bleiben alle Projekte erhalten. Sie öffnen sie weiter, spielen sie ab und schneiden, auch Projekte mit fertiger Mischung.

}}## 2 Die Oberfläche

Das Hauptfenster besteht aus drei festen Bereichen: oben die Kopfleiste, in der Mitte die Arbeitsfläche und unten die Transportleiste mit den Knöpfen für Wiedergabe und Aufnahme. Die Arbeitsfläche zeigt immer die Zeitleiste, darüber blenden Sie Video, Prompter und Skript-Editor nach Bedarf ein. Zwischen Arbeitsfläche und Transportleiste kann die Navigationszeile eingeblendet werden.

{{}{### 2.9 Bedienung mit dem Finger

| Geste | Wirkung |
|-------|---------|
| Tippen | Auswählen, Taste drücken, Abspielkopf setzen |
| Lange tippen (etwa eine halbe Sekunde) | Öffnet das Kontextmenü, zum Beispiel an Regionen, Spurköpfen, Marken, Klangmodulen und Tasten wie **REC** und **PRE** |
| Doppeltippen | Wert eingeben oder zurücksetzen, Marke löschen |
| Ziehen mit einem Finger | Region verschieben, Zeitbereich aufziehen, Regler bewegen |
| Zwei Finger verschieben | Zeitleiste scrollen |
| Zwei Finger auf- und zuziehen | Zoomen: waagerecht die Zeit, senkrecht die Spurhöhe |

Eine gesperrte Taste nennt beim Antippen den Grund.

**Regionen in der Zeitleiste:** Ziehen verschiebt eine Region, egal wo Sie sie anfassen. Tippen Sie eine Region an, erscheinen ihre Griffe ([Abschnitt 6.1](#k6-1)).

**Mit Tastatur, Maus oder Trackpad:** Schließen Sie eine Tastatur an, gelten die Tastenkombinationen in diesem Handbuch ([Anhang A](#anhang-a)). Mit Maus oder Trackpad entspricht der Rechtsklick dem langen Tippen.

}}### 2.1 Kopfleiste

Die Elemente von links nach rechts:

| Element                   | Funktion                                                                                                                           |
|---------------------------|------------------------------------------------------------------------------------------------------------------------------------|
{{| DATEI                     | Neues Projekt, Öffnen, Zuletzt verwendet, Speichern, Speichern unter, Vorlagen ([Kapitel 15](#k15))                                |}{| Drei Striche              | Hauptmenü mit Bearbeiten, Ansicht, Einstellungen und den Angaben zur App ([Abschnitt 2.5](#k2-5)) |
| DATEI                     | Neues Projekt, Öffnen, Zuletzt verwendet, Speichern, Speichern unter, Vorlagen, Übergabe an den Mac ([Kapitel 15](#k15)) |}}
| PROJEKT...                | Projekteinstellungen: Abtastrate, Bildrate, Startzeitcode, Profil, Mischart                                                                 |
{{| Projektname mit Pfeil      | Ihre}{| Listensymbol mit Pfeil    | Ihre}} **Sessions**: zwischen mehreren Projekten wechseln ([Abschnitt 15.4](#k15-4)) |
| VIDEO, PROMPTER, SKRIPT   | Video, Prompter und Skript-Editor über der Zeitleiste ein- und ausblenden ([Abschnitt 2.2](#k2-2))                                |
| MIXER                     | Mixer über das Hauptfenster legen ([Abschnitt 2.2](#k2-2))                                                                     |
| MEDIA                     | Medienablage ein- und ausblenden                                                                                                   |
| VIDEO LADEN               | Video öffnen. Ist ein Video geladen, erscheint daneben ein x zum Entfernen. Das Entfernen lässt sich rückgängig machen.            |
| PEGEL                     | Pegel-Check für das Mikrofon                                                                                                       |
| A/V...                    | Audio- und Videoeinstellungen (Interface, Ein- und Ausgang)                                                                        |

{{Das Benutzerhandbuch öffnen Sie über das App-Menü: voyzSESSION PRO \> Benutzerhandbuch (Cmd+Shift+/). Es liegt in der App und funktioniert ohne Internetverbindung.

Während der Testphase zeigt ein Schild mit der Aufschrift TEST die verbleibenden Tage. Gibt es eine neue Version, erscheint ein Schild UPDATE, das zur Downloadseite führt.

}{Dieses Handbuch öffnen Sie im Hauptmenü mit **Benutzerhandbuch**. Es liegt in der App und funktioniert ohne Internetverbindung.

}}### 2.2 Video, Prompter und Skript-Editor

Über der Zeitleiste stehen bis zu drei Bereiche. Jeden blenden Sie einzeln ein und aus: mit **VIDEO**, **PROMPTER** und **SKRIPT** in der Kopfleiste oder im Menü Ansicht (Cmd+1, Cmd+2, Cmd+3). Eine blaue Taste zeigt, dass der Bereich eingeblendet ist. Die Zeitleiste ist immer zu sehen.

| Eingeblendet                          | Anordnung                                                       |
|---------------------------------------|-----------------------------------------------------------------|
| Nichts                                | Nur die Zeitleiste, über die volle Höhe                         |
| Ein Bereich                           | Über die ganze Breite                                           |
| Prompter oder Skript-Editor und Video | Text links, Video rechts                                        |
| Prompter und Skript-Editor            | Übereinander, der Prompter oben. Mit Video stehen beide links   |

- Den Trenner über der Zeitleiste ziehen Sie nach oben für mehr Zeitleiste und nach unten für mehr Platz darüber.
- Den Trenner zwischen Text und Video ziehen Sie nach rechts für mehr Text und nach links für ein größeres Video. Breiter als das Bild bei dieser Höhe wird das Video nicht; ein größeres Bild bekommen Sie über mehr Höhe.
- Ein Doppelklick auf einen Trenner stellt die automatische Aufteilung wieder her.
- Welche Bereiche eingeblendet sind und wo die Trenner stehen, speichert das Projekt. Ein neues Projekt zeigt Video und Prompter.

**MIXER** legt den Mixer über das Hauptfenster. Ein weiterer Klick auf **MIXER** oder ein Klick auf **VIDEO**, **PROMPTER** oder **SKRIPT** schließt ihn.

### 2.3 Transportleiste

{{- **Links:** Widerrufen und Wiederholen, ein Wippschalter für den Zoom der Zeitachse und einer für die Spurhöhe.
- **Mitte:** }{Die Transportleiste hat zwei Reihen. Die obere gehört dem Aufnehmen und Abspielen, die untere dem Bearbeiten und Ausgeben.

- **Oben links:** }}\|\<\< (zum Anfang), Zurückspulen, **PLAY/STOP**, **REC**, **LOOP**, Vorspulen, \>\>\| (zum Ende). Ein kurzer Druck auf eine Spultaste springt 1 Sekunde, gedrückt halten spult mit zunehmender Geschwindigkeit bis zum 32-fachen Tempo.
- {{**Positionszähler:**}{**Oben in der Mitte, Positionszähler:**}} zeigt die aktuelle Position, rot bei Aufnahme, grün bei Wiedergabe. Nach einem Klick können Sie eine Zeit eingeben. Per Rechtsklick wählen Sie die Anzeige in Timecode, Minuten:Sekunden oder Samples.
- {{**Aufnahmegruppe:**}{**Oben rechts, Aufnahmegruppe:**}} **V-PUNCH** (Punch per Spracherkennung), **PRE** (Vorlauf vor der Aufnahme, 0 bis 10 Sekunden) und **POST** (Nachlauf nach dem Punch-Out).
{{- **Rechts:** der Umschalter}{- **Unten links:** Widerrufen und Wiederholen, das Raster ([Abschnitt 6.5](#k6-5)), **SHUFFLE** ([Abschnitt 6.3](#k6-3)) und das Wiedergabetempo.
- **Unten rechts:** der Umschalter}} **ASSIST \| MANUAL**, die Taste für die Mischart (sie zeigt die aktive, zum Beispiel **BEITRAG** oder **TRAILER**, [Abschnitt 7.1](#k7-1)), der Knopf **AUTO MIX** (nur im Assist-Modus) und **EXPORT**.

{{Unter den Knöpfen liegt eine Hinweiszeile, in der die App}{In der unteren Reihe liegt zwischen den Tasten eine Hinweiszeile, in der die App}} den aktuellen Vorgang meldet, etwa „Mischung wird gerechnet...“. Erfolgsmeldungen erscheinen in Grün. Leuchtet **AUTO MIX** blau, passt die gespeicherte Mischung nicht mehr zum Projekt und sollte neu berechnet werden.

**Wiedergabetempo:** Der Knopf rechts neben **SHUFFLE** zeigt das Tempo der Wiedergabe, ab Werk **1x**. Ein Klick öffnet die Stufen von **0.5x** bis **3x**, dieselben stehen unter Ansicht \> **Wiedergabetempo**. Die Tonhöhe bleibt gleich. So hören Sie lange Interviews schneller durch oder prüfen eine Stelle langsamer. Das Tempo wirkt nur auf die Wiedergabe: Export, Bounce und Aufnahme laufen immer im normalen Tempo. Während einer Aufnahme, bei einer scharf geschalteten Spur, beim Mithören eines Eingangs {{und wenn der Rechner nicht mitkommt}{und wenn das iPad nicht mitkommt}} (dann bis zum Stopp, mit Hinweis), spielt die Wiedergabe mit 1x; der Knopf wird dann grau. Die Rauschunterdrückung läuft im Tempo mit. Zähler, Abspielkopf und Bild zeigen die Stelle, die gerade zu hören ist. Das Tempo wird mit dem Projekt gespeichert.

### 2.4 Navigationszeile

Die Navigationszeile blenden Sie über Ansicht \> Navigationszeile ein und aus. Sie zeigt das ganze Projekt als Wellenform. Ein Klick springt an die gewählte Stelle. Ein Rahmen markiert den sichtbaren Ausschnitt der Zeitleiste, {{den Sie mit der Maus verschieben können}{den Sie mit dem Finger verschieben können}}.

Links geben Sie **START**, **ENDE** und **LÄNGE** des Bereichs ein. Rechts liegen die Knöpfe für Marken: **MK +** setzt eine Marke, die Knöpfe **MK** mit Pfeil springen zur vorigen oder nächsten Marke, **MARKER** zeigt alle Marken und Kapitel zum Anspringen und setzt am Abspielkopf ein Kapitel ([Abschnitt 12.5](#k12-5)). Ein Projekt kann bis zu 999 Marken enthalten.

{{### 2.5 Menüleiste}{### 2.5 Hauptmenü und Menü Datei

Das Hauptmenü (drei Striche links oben) enthält die Menüs Bearbeiten, Ansicht und Einstellungen. Das Menü Datei öffnen Sie mit **DATEI**. Die Tastenkombinationen gelten mit angeschlossener Tastatur.}}

| Menü            | Eintrag                                                                                      | Tastenkombination   |
|-----------------|----------------------------------------------------------------------------------------------|---------------------|
{{| voyzSESSION PRO | Über pegelWERK voyzSESSION PRO..., Stream Deck: Plugin installieren..., Stream Deck: Belegung laden | |
| voyzSESSION PRO | Benutzerhandbuch                                                                             | Cmd+Shift+/         |
| voyzSESSION PRO | Protokoll im Finder zeigen                                                                   |                     |
| voyzSESSION PRO | pegelWERK voyzSESSION PRO beenden                                                            | Cmd+Q               |
}{| Hauptmenü       | Benutzerhandbuch                                                                             | Cmd+Shift+/         |
| Hauptmenü       | Über pegelWERK voyzSESSION PRO...                                                            |                     |
}}| Datei | Neues leeres Projekt | Cmd+N |
| Datei | Neues Projekt mit Sprecherspur, Neu aus Vorlage ([Kapitel 15](#k15)) |  |
| Datei | Projekt öffnen... | Cmd+O |
| Datei | Zuletzt verwendet |  |
| Datei | Speichern | Cmd+S |
| Datei | Speichern unter... | Cmd+Shift+S |
| Datei | Zurück zur gespeicherten Fassung, Zurück zu Backup ([Kapitel 15](#k15)) |  |
| Datei | Aktuelles als Vorlage speichern... ([Kapitel 15](#k15)) |  |
{{}{| Datei | An den Mac übergeben... ([Abschnitt 15.9](#k15-9)) |  |
}}{{| Datei           | AAF importieren... ([Abschnitt 3.5](#k3-5))                                                 |                     |
}{}}| Datei           | Hindenburg-Projekt importieren... ([Abschnitt 3.5](#k3-5))                                  |                     |
| Datei           | Reconform... ([Abschnitt 6.13](#k6-13))                                                      |                     |
| Datei           | Export-Warteschlange... ([Abschnitt 12.9](#k12-9))                                           |                     |
| Bearbeiten      | Widerrufen, Wiederholen                                                                      | Cmd+Z, Cmd+Shift+Z  |
| Bearbeiten      | Undo-Verlauf                                                                                 |                     |
| Bearbeiten      | Ausschneiden, Kopieren, Einfügen                                                             | Cmd+X, Cmd+C, Cmd+V |
| Bearbeiten      | Löschen                                                                                      | Entf oder Rücktaste |
| Bearbeiten      | Löschen und nachrücken, Zeit einfügen                                                        |                     |
| Bearbeiten      | Alles auswählen                                                                              | Cmd+A               |
| Bearbeiten      | Spot..., Position sperren, Sync-Punkt am Abspielkopf setzen                               |                     |
| Bearbeiten      | Am Raster einrasten (ein/aus)                                                                |                     |
| Bearbeiten      | Beep, Stimme verfremden, Wörter durch Beep ersetzen ... ([Abschnitt 6.14](#k6-14))              |                     |
| Ansicht         | Video, Prompter, Skript-Editor (je ein/aus) ([Abschnitt 2.2](#k2-2))                         | Cmd+1, Cmd+2, Cmd+3 |
| Ansicht         | Navigationszeile (ein/aus) ([Abschnitt 2.4](#k2-4))                                          |                     |
| Ansicht         | Lautheitsverlauf (ein/aus) ([Abschnitt 12.12](#k12-12))                                      |                     |
{{}{| Ansicht         | Kapitel ([Abschnitt 12.5](#k12-5))                                                          | Cmd+Shift+K         |
}}| Ansicht         | Zoom: Einzoomen, Auszoomen                                                                   | Cmd+=, Cmd+Minus    |
| Ansicht         | Zoom: Auf Auswahl zoomen, Ganzes Projekt zeigen                                              | Z, 0                |
| Ansicht | Wiedergabetempo: 0.5x bis 3x ([Abschnitt 2.3](#k2-3)) | |
| Einstellungen   | Allgemein...                                                                                 | Cmd+,               |
| Einstellungen   | Audio/Video...                                                                               |                     |
| Einstellungen   | Tastaturbefehle... ([Abschnitt 15.5](#k15-5))                                                | Alt+K               |
| Einstellungen   | Crossfade bei Überlappung (ein/aus)                                                          |                     |
{{| Fenster         | Kabinenfenster                                                                               | Cmd+Shift+B         |
| Fenster         | Kapitel                                                                                      | Cmd+Shift+K         |
| Fenster         | Videofenster                                                                                 | Cmd+9               |
| Fenster         | Video auf: Automatisch, ein externer Bildschirm, Als Fenster, Timecode einblenden ([Abschnitt 13.4](#k13-4)), Videohardware ([Abschnitt 13.5](#k13-5)) |                     |
}{| Einstellungen   | Abo... ([Abschnitt 1.4](#k1-4))                                                              |                     |
}}
Das Menü Bearbeiten beschreibt [Abschnitt 6.4](#k6-4).

Neues Projekt, Öffnen, Speichern, Zurück zur gespeicherten Fassung, Backups und {{Vorlagen finden Sie im Knopf **DATEI** in der Kopfleiste und im Menü Datei der Menüleiste.}{Vorlagen finden Sie im Menü **DATEI** in der Kopfleiste.}}

## 3 Erste Schritte

Dieses Kapitel führt vom leeren Projekt bis zur ersten Aufnahme.

### 3.1 Projekt anlegen und speichern

1.  Wählen Sie **DATEI** \> **Neues leeres Projekt** (Cmd+N). Für eine reine Sprecheraufnahme gibt es **Neues Projekt mit Sprecherspur**, für einen Podcast **Neu aus Vorlage** \> **Podcast (4 Spuren, -16 LUFS)**. Ein vorhandenes Projekt öffnen Sie mit Cmd+O.
2.  Speichern Sie das Projekt sofort mit **DATEI** \> **Speichern...** (Cmd+S){{, am besten auf einer SSD mit ausreichend Platz.}{. Geben Sie ihm einen Namen. Projekte liegen auf dem iPad immer im Ordner `Projects` der App; in der App Dateien finden Sie ihn unter **Auf meinem iPad** \> **voyzSESSION**.}}

Die App schreibt Aufnahmen direkt in den Projektordner. Bei einem noch nicht gespeicherten Projekt erscheint beim ersten Druck auf **REC** die Meldung „Aufnahme braucht einen Projektordner“.

Wenn Sie häufig mit derselben Spuraufteilung arbeiten, legen Sie neue Projekte über **DATEI** \> **Neu aus Vorlage** an ([Kapitel 15](#k15)).

### 3.2 Audiogerät einrichten

1.  Klicken Sie in der Kopfleiste auf **A/V...**.
2.  {{Wählen Sie unter **AUSGANG** Ihren Kopfhörerausgang bzw. Ihr Interface und unter **EINGANG** Ihr Mikrofon.}{Das Gerät bestimmt iPadOS: Schließen Sie ein Interface oder ein USB-Mikrofon an, benutzt die App es von selbst. Bei einem Interface mit mehreren Eingängen wählen Sie den Eingang im Spurkopf ([Abschnitt 4.1](#k4-1)).}}
3.  Wenn Sie sich direkt über das Interface abhören (Direct Monitor am Gerät), lassen Sie **Direktes Hardware-Monitoring (Software-Monitor stumm)** eingeschaltet. {{Ohne diese Möglichkeit schalten Sie die Option aus. Dann hören Sie sich über die Software.}{Ohne diese Möglichkeit schalten Sie die Option aus. Dann hören Sie sich über die App. Dafür brauchen Sie einen Kopfhörer, am besten am Kabel, denn Bluetooth verzögert den Ton. Über den Lautsprecher des iPads käme es zur Rückkopplung, deshalb lässt die App das Mikrofon dort stumm.}}

Nehmen Sie immer mit Kopfhörer auf. Bei Wiedergabe über Lautsprecher gelangt der Ton des Videos in das Mikrofon.

### 3.3 Mikrofon einpegeln (Pegel-Check)

Den Pegel-Check öffnen Sie über **PEGEL** in der Kopfleiste. In der Grundeinstellung erscheint er beim Start nicht von selbst.

{{1.  Wählen Sie oben das Mikrofon.
}{1.  Prüfen Sie oben den Eingang.
}}2.  Sprechen Sie einige Sätze in der Lautstärke, in der Sie später aufnehmen.
3.  Stellen Sie die Vorverstärkung (Gain) am Interface so ein, dass die Anzeige „Optimaler Pegel“ meldet.

| Anzeige         | Spitzenpegel    | Maßnahme                                          |
|-----------------|-----------------|---------------------------------------------------|
| Kein Signal     | unter -50 dBFS  | Kabel, Mikrofonauswahl und Phantomspeisung prüfen |
| Zu leise        | unter -18 dBFS  | Gain am Interface erhöhen                         |
| Optimaler Pegel | -18 bis -3 dBFS | Einstellung beibehalten                           |
| Zu laut         | über -3 dBFS    | Gain verringern, sonst verzerrt die Aufnahme      |

Im selben Fenster wählen Sie das Lautheitsprofil, also die Norm, für die Sie liefern, zum Beispiel EBU/ARD-ZDF oder Podcast. Der Haken „Beim nächsten Start nicht mehr zeigen“ ist ab Werk gesetzt. Soll der Pegel-Check bei jedem Start erscheinen, entfernen Sie den Haken oder schalten Sie ihn unter Einstellungen \> Allgemein ein.

### 3.4 Video laden

{{1.  Klicken Sie auf **VIDEO LADEN** oder ziehen Sie die Datei in das Fenster.
2.  Unterstützt werden MP4, MOV, M4V und MXF. WebM wird nicht unterstützt.
3.  Bei MXF erstellt die App zunächst eine Abspielkopie (Proxy). Ein Fortschrittsbalken zeigt den Vorgang an. Beim nächsten Öffnen wird die Kopie wiederverwendet.
}{1.  Tippen Sie auf **VIDEO LADEN** und wählen Sie die Datei, zum Beispiel aus iCloud Drive oder von einem USB-Stick.
2.  Unterstützt werden MP4, MOV und M4V. MXF öffnet nur die Mac-Fassung.
3.  Die App kopiert das Video in ihren eigenen Ordner. Bei großen Dateien dauert das einen Moment. Die Kopie liegt in der App Dateien im Ordner `Videos` der App; brauchen Sie sie nicht mehr, löschen Sie sie dort.
}}
{{Hat das Video mehr als zwei Tonspuren, was bei MXF häufig vorkommt, erscheint}{Hat das Video mehr als zwei Tonspuren, erscheint}} das Fenster „Welche Tonspuren sollen ins Projekt?“:

- Setzen Sie bei jeder benötigten Spur einen Haken. In der Grundeinstellung ist keine Spur ausgewählt.
- Mit der Klammer neben einem Paar (1+2, 3+4 usw.) legen Sie zwei Monospuren als eine Stereospur an.
- **Wählen Sie für jede Zeile die Rolle:** IT-Vormischung, Sprecher, O-Ton, Musik, Atmo, Stadion oder Effekte. Die Rolle steuert später den AUTO MIX ([Kapitel 7](#k7)).
- **Importieren** übernimmt die Auswahl. Wenn Sie das Fenster stattdessen schließen, wird der gesamte Import abgebrochen.

Videos mit einer oder zwei Tonspuren werden ohne Rückfrage ohne Rolle übernommen.

**Mit einer Vorlage:** Enthält das Projekt leere Zuspielspuren aus einer Vorlage ([Abschnitt 15.4](#k15-4)), landet der Ton des Videos auf diesen Spuren. Das Fenster ist dann vorbelegt, Haken und Rollen stehen wie in der Vorlage. Ein Hinweis nennt, wie viele Spuren auf die vorhandenen Spuren der Vorlage kommen. Sie bestätigen mit **Importieren**, damit Sie eine abweichende Spurzahl im neuen Material sehen, bevor sie wirkt. Bei Videos mit einer oder zwei Tonspuren ordnet die App ohne Rückfrage zu. Vorbelegt wird nur, wenn Spurnummer und Format (mono oder stereo) zur Vorlage passen, sonst entstehen wie bisher neue Spuren.

{{Eine Sequenz aus dem Videoschnitt übernehmen Sie über eine AAF-Datei ([Abschnitt 3.5](#k3-5)).

}{}}{{### 3.5 Sequenz aus dem Schnitt importieren (AAF)

Mit Datei \> **AAF importieren...** holen Sie die Tonspuren einer Sequenz aus dem Videoschnitt in das offene Projekt, zum Beispiel aus Avid Media Composer, Adobe Premiere Pro oder DaVinci Resolve. Die Spuren werden hinzugefügt, jeder Clip liegt an seiner Timecode-Position.

1.  Datei \> **AAF importieren...** wählen und die AAF-Datei öffnen.
2.  Im Fenster „AAF importieren“ entscheiden, ob **Clip-Pegel aus dem Schnitt übernehmen** gilt. In der Grundeinstellung ist der Schalter aus: Clip-Lautstärke und Pegel-Keyframes aus dem Schnitt werden ignoriert, und der AUTO MIX arbeitet mit dem Rohmaterial. Eingeschaltet wirken sie zusätzlich zur Pegelung des AUTO MIX, als Clip-Gain-Linie am Take.
3.  **Importieren** klicken. Die App liest die Sequenz und dekodiert die Medien. Ein Fortschrittsbalken zeigt den Vorgang.
4.  Liegen Mediendateien nicht unter dem Pfad, der im AAF steht, erscheint „Mediendateien nicht gefunden“. Mit **Ordner wählen ...** sucht die App in einem Ordner samt Unterordnern danach, mit **Ohne sie importieren** fehlen die betroffenen Clips.
5.  Die Rollen prüfen (siehe unten) und bestätigen.

Die Medien dürfen im AAF eingebettet oder als eigene Dateien verknüpft sein, auch als MXF OP-Atom aus Avid. Übernommen werden Clips, Clipnamen, Blenden, Spur-Pan und Pan-Automation. Monopaare, die im Schnitt eine Stereospur bilden, werden zu Stereospuren zusammengelegt. In ein leeres Projekt übernimmt die App den Startzeitcode der Sequenz. Enthält das Projekt bereits Material, werden die Clips nach dem Timecode des Projekts platziert.

**Rollen:** Damit der AUTO MIX die Spuren richtig behandelt, bekommt jede Spur eine Rolle ([Abschnitt 7.1](#k7-1)).

- **Aus den Spurnamen:** Heißt eine Monospur zum Beispiel „Sprecher“, „Sprecherin“, „Voice“, „Voiceover“, „Narrator“ oder „Kommentar“, wird sie eine Sprecherspur. Namen wie „Musik“, „Music“, „Atmo“ oder „FX“ ergeben die passende Rolle.
- **Aus dem Inhalt:** Für Spuren ohne Rolle im Namen hört die App in den Ton und schlägt im Fenster „Rollen aus dem Inhalt“ eine Rolle vor: O-Ton, Musik, Effekte oder Atmo. Sprache wird dabei immer als O-Ton vorgeschlagen, denn die Sprecherspur für den Off-Text entsteht meist erst danach bei der Aufnahme. Prüfen Sie die Vorschläge und stellen Sie sie bei Bedarf um. **Ohne Inhaltsrollen** importiert diese Spuren ohne Rolle.
- **Clips ohne Sprache auf Sprachspuren:** Liegt auf einer O-Ton- oder Sprecherspur ein Clip ohne Sprache, etwa ein Geräusch oder Raumton, würde der AUTO MIX ihn wie Sprache pegeln. Die App listet solche Clips auf. Angehakte Clips kommen auf eine eigene Spur mit passender Rolle. **Clips auf ihren Spuren lassen** übernimmt alles unverändert.

Nach dem Import fasst ein Bericht zusammen, was übernommen wurde und was nicht. Nicht übernommen werden unter anderem Clip- und Spureffekte, Zeitverzerrungen (die Clips laufen in Originalgeschwindigkeit), Pan an einzelnen Clips und besondere Blendenformen, die durch die Standardform ersetzt werden. Bei Clips mit mehr als zwei Kanälen werden Kanal 1 und 2 übernommen. Der Import ist während einer Aufnahme oder beim Speichern nicht möglich.

}{### 3.5 Hindenburg-Projekt importieren

}}{{**Hindenburg-Projekt übernehmen:** }{}}Mit Datei \> **Hindenburg-Projekt importieren...** kommt ein Projekt aus Hindenburg (Datei `.nhsx`) {{auf demselben Weg }{}}in das offene Projekt.{{ Sie können die Datei auch in das Fenster ziehen.}{}}

- Übernommen werden Spuren, Regionen mit Position, Länge und Namen, Blenden, stummgeschaltete Regionen und Spuren, Panorama, Regionsgruppen, der vorhandene Text mit Sprechern und die Ablage.
- **Regionspegel und Spurlautstärke übernehmen** ist in der Grundeinstellung{{ aus, wie beim AAF.}{ aus.}} Eingeschaltet kommen Regionspegel, Pegelverläufe und die Spurlautstärke mit.
- In ein leeres Projekt kommen auch Kapitel, Marken und die Angaben zur Folge. Enthält das Projekt schon Material, werden die Kapitel zu Marken.
- Die Spuren Speak, Interview, Ambience und Music bekommen ihre Rolle aus dem Namen.
- Nicht übernommen werden Effekte und Solo. Der Bericht nach dem Import nennt sie.
- Die Audiodateien des Projekts müssen erreichbar sein. Sonst fragt die App nach dem Ordner.

### 3.6 Erste Aufnahme

1.  Klicken Sie im Spurkopf der Sprecherspur auf **R**, um die Spur scharf zu schalten. Die Taste leuchtet rot.
2.  Drücken Sie **REC**{{ oder die Taste R}{}}. Nach dem Vorlauf (**PRE**, Grundeinstellung 4 Sekunden) beginnt die Aufnahme.
{{3.  Beenden Sie Aufnahme und Wiedergabe mit der Leertaste. **STOP REC** oder die Taste R beendet nur die Aufnahme, die Wiedergabe läuft weiter.
4.  Mit der Leertaste spielen Sie die Aufnahme ab.}{3.  Beenden Sie Aufnahme und Wiedergabe mit **PLAY/STOP**. **STOP REC** beendet nur die Aufnahme, die Wiedergabe läuft weiter.
4.  Mit **PLAY/STOP** spielen Sie die Aufnahme ab.

Die Aufnahme läuft weiter, wenn Sie zu einer anderen App wechseln oder das iPad sperren. Solange die App aufnimmt oder abspielt, schaltet sich der Bildschirm nicht von selbst aus. Ein Anruf beendet die Aufnahme; was bis dahin aufgenommen wurde, bleibt erhalten.}}

[Kapitel 4](#k4) beschreibt die Aufnahme ausführlich, [Kapitel 7](#k7) die automatische Mischung und [Kapitel 12](#k12) den Export.

## 4 Aufnehmen

Aufgenommen wird auf jede Spur, die scharf geschaltet ist. Es können mehrere Spuren gleichzeitig scharf geschaltet sein, und jede davon ist hörbar, wie in anderen DAWs auch.

### 4.1 Spurkopf

| Taste   | Name                         | Funktion                                                                                                                                  |
|---------|------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| R       | Scharf schalten              | REC nimmt auf dieser Spur auf.{{ Alt+Klick wirkt auf alle Spuren.}{}}                                                                           |
| I       | Eingang abhören (INPUT ONLY) | Ein: Der Eingang ist immer hörbar, auch bei der Wiedergabe und ohne R. Aus (Auto Input): Bei scharf geschalteter Spur ist der Eingang nur im Stillstand und während der Aufnahme hörbar. Aufgenommen wird nur mit R. |
| M       | Stumm                        | Spur stummschalten                                                                                                                        |
| S       | Solo                         | Nur diese Spur hören                                                                                                                      |
| AC      | AutoCut                      | Schneidet die nächste Aufnahme automatisch an den Pausen                                                                                  |
| MM      | Mic Mix | Automatische Mischung mehrerer Mikrofone: die gerade sprechende Spur ist laut, die anderen werden abgesenkt. Jeder Klick eine Stufe weiter (MM1 bis MM3, dann aus) |
| IMPORT  | Import                       | Audiodatei auf diese Spur holen                                                                                                           |
| Eingang | Eingangswahl                 | Eingang des Interfaces, der auf die Spur geht                                                                                             |

{{Die Taste I erscheint, wenn das Hardware-Monitoring ausgeschaltet ist, und bei Spuren mit dem Eingang voyzSESSION Return immer.}{Die Taste I erscheint, wenn das Hardware-Monitoring ausgeschaltet ist ([Abschnitt 15.2](#k15-2)).}} **R** und **I** können Sie auch während der Wiedergabe umschalten; der Ton läuft dabei ohne Unterbrechung weiter.

Die Taste MM erscheint auf Sprecher- und O-Ton-Spuren. Alle Spuren mit MM bilden eine gemeinsame Gruppe, Sprecher und O-Ton zusammen. Sie wirkt ab zwei Spuren, in der Abhöre wie im Export. MM2 und MM3 geben einer Spur Vorrang vor Spuren mit MM1. Bei einer Stereospur zählen beide Kanäle.{{ Der Cue zum Sprecher bekommt die Spuren ohne diese Absenkung.}{}} Lässt sich MM nicht einschalten, hängt die Sidechain der Spur von ihrer eigenen Gruppe ab ([Abschnitt 8.6](#k8-6)); die App meldet das.

Neue Spuren legen Sie mit **+ Spuren** über den Spurköpfen an. Im Fenster **Neue Spuren** wählen Sie **Anzahl** (1 bis 16), **Format** (Mono oder Stereo), **Rolle** und **Ausgang** und klicken auf **Anlegen**. Sprecherspuren sind immer mono. Der Ausgang steht in der Grundeinstellung auf **Gruppe der Rolle**: Sprecherspuren laufen in die Gruppe VOICE, Spuren mit jeder anderen Rolle in die Gruppe IT. Fehlt diese Gruppe, läuft die neue Spur auf den Master. Einen anderen Ausgang wählen Sie hier nur im Manual-Modus ([Abschnitt 8.4](#k8-4)). Jede neue Spur bekommt den nächsten freien Eingang des Interfaces. Ein Projekt hat höchstens 32 Spuren.

Per Rechtsklick auf den Spurkopf oder über das Zahnrad erreichen Sie weitere Befehle:

- **Umbenennen ...**, **Ausgang** ([Abschnitt 8.4](#k8-4)), **Nach oben verschieben**, **Nach unten verschieben**
- **Referenzstimme** (nur Sprecherspuren), Stereo zusammenlegen oder trennen, **Ansicht**
- **Rolle:** ändert die Rolle der Spur, auch die einer Sprecherspur. Bekommt eine Sprecherspur eine andere Rolle, wird sie zur Zuspielspur. Das geht nicht bei der Tonspur eines Videos. Zur Sprecherspur kann nur eine Monospur werden.
- **Spur duplizieren**, **Inaktiv schalten** bzw. **Aktiv schalten**, **Spur ausblenden**, **Alle Spuren zeigen**, **Spurhöhe** ([Abschnitt 6.9](#k6-9))
- **Render in Place...** (nur im Manual-Modus, [Abschnitt 12.11](#k12-11))
- **Spur löschen**

{{Spuren lassen sich auch durch Ziehen am Spurkopf verschieben. Mit Cmd- oder Shift-Klick wählen Sie mehrere Spuren aus.}{Spuren lassen sich auch durch Ziehen am Spurkopf verschieben. Mehrere Spuren wählen Sie mit angeschlossener Tastatur aus: Cmd oder Shift halten und die Spurköpfe antippen.}} Die letzte Sprecherspur kann nicht gelöscht werden. Die Farbe einer Spur ändern Sie im Mixer per Doppelklick auf den Spurnamen.

### 4.2 Vorlauf, Vorzähler und Nachlauf

- **PRE** (Pre-Roll) bestimmt, wie lange das Video vor dem Aufnahmepunkt anläuft. Einstellbar sind 0 bis 10 Sekunden, die Grundeinstellung ist 4 Sekunden. Per Doppelklick auf die Zahl geben Sie einen Wert ein.
- **POST** (Post-Roll) bestimmt, wie lange die Wiedergabe nach dem Ende einer Bereichsaufnahme weiterläuft.
- Während des Vorlaufs zählt der Knopf herunter (zum Beispiel „**PRE** 3.2s“), danach zeigt er **STOP REC**.{{ Ein Druck während des Vorlaufs bricht ab. Während der Aufnahme beendet er nur die Aufnahme, die Wiedergabe läuft weiter: So steigen Sie in einem Durchgang mehrmals ein und aus. Die Leertaste hält beides an.}{ Ein Druck während des Vorlaufs bricht ab. Während der Aufnahme beendet er nur die Aufnahme, die Wiedergabe läuft weiter: So steigen Sie in einem Durchgang mehrmals ein und aus. **PLAY/STOP** hält beides an.}}
- **REC während der Wiedergabe** nimmt sofort am Abspielkopf auf, ohne Sprung und ohne Vorlauf (Punch-In im Lauf). Der Vorlauf gilt nur beim Start aus dem Stillstand.
- Wird über einen vorhandenen Take aufgenommen, ersetzt die neue Aufnahme den überlappten Teil. Was davor und dahinter liegt, bleibt erhalten. Ein Take, den die neue Aufnahme ganz überdeckt, wird nicht verworfen. Er kommt in die Take-Liste ([Abschnitt 4.6](#k4-6)).

**Vorzähler und Streamer:** Mit einem Rechtsklick auf **PRE** wählen Sie, wie der Einsatz angekündigt wird.

| Eintrag             | Wirkung                                                                                                                                                      |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Klick jede Sekunde  | Ein Klick in jeder Sekunde des Vorlaufs (Grundeinstellung)                                                                                                   |
| Drei Pieptöne (ADR) | Pieptöne mit 1 kHz bei 3, 2 und 1 Sekunde vor dem Einsatz, der vierte Ton bleibt still. Bei einem kürzeren Vorlauf erklingen nur die verbleibenden Töne. |
| Kein Vorzähler      | Kein Ton im Vorlauf                                                                                                                                          |
| Streamer im Bild    | Ein weißer Balken läuft während des Vorlaufs von links nach rechts und erreicht den rechten Rand genau am Einsatz                                            |

{{Der Vorzähler ist auch im Cue zu hören, also in der Kabine und bei der Gegenstelle der Fernvertonung. Den Streamer zeigen das Kabinenfenster und das Videofenster über dem Bild. Im Hauptfenster läuft er im Zeitcode-Streifen unter dem Video.}{Der Streamer läuft im Zeitcode-Streifen unter dem Video.}} Die Wahl gilt für alle Projekte, wie die Länge des Vorlaufs.

### 4.3 Bereich, Loop und Punch

Oben im Lineal liegt eine Leiste für einen Bereich. Dieser Bereich gilt sowohl für den Loop als auch für die Aufnahme im Bereich.

- **Bereich anlegen:** In der leeren Leiste ziehen. Ziehen an einer Kante ändert die Länge, Ziehen in der Mitte verschiebt den Bereich, ein Doppelklick löscht ihn. Start, Ende und Länge lassen sich auch in der Navigationszeile eingeben.
- {{**LOOP** oder die Taste L wiederholt}{**LOOP** wiederholt}} den Bereich. Ist kein Bereich gesetzt, verwendet die App den sichtbaren Ausschnitt.
- **Aufnahme nur im Bereich (Punch):** Ein Rechtsklick auf **REC** schaltet zwischen „Aufnahme bis STOP“ und „Aufnahme im Bereich“ um. Im zweiten Fall wird der Bereich orange dargestellt, und die Aufnahme beginnt und endet genau an seinen Kanten. Drücken Sie REC während der Wiedergabe vor dem Bereich, wartet die Aufnahme auf seinen Anfang. Der Knopf zeigt bis dahin die Wartezeit (zum Beispiel „**PUNCH** 2.5s“). Innerhalb des Bereichs beginnt die Aufnahme sofort. Liegt der Abspielkopf hinter dem Bereich oder knapp vor seinem Ende, hält die Wiedergabe an, und die Aufnahme startet wie aus dem Stillstand mit Vorlauf.

### 4.4 Voice Punch

Mit **V-PUNCH** setzen Sie nach einem Versprecher den Einstiegspunkt per Sprache:

1.  Drücken Sie **V-PUNCH**.
2.  Sprechen Sie die letzten fehlerfreien Worte vor dem Versprecher.
3.  Die App sucht diese Stelle, setzt den Einstieg in die Pause danach, spielt den Vorlauf ab und startet die Aufnahme. Ab dort sprechen Sie neu.

{{Mit Shift+Klick auf **V-PUNCH** sprechen Sie zusätzlich}{Halten Sie **V-PUNCH** gedrückt, können Sie im Menü **Nur den Versprecher ersetzen (danach sagen, wie es weitergeht)** wählen. Sie sprechen dann zusätzlich}} die ersten Worte nach dem Fehler. Dann wird nur der fehlerhafte Teil ersetzt, und das Original läuft danach weiter.

Voraussetzungen: Das Projekt ist gespeichert, der Prompter ist eingeblendet, der Transport steht, eine Sprecherspur ist scharf geschaltet, die Spracherkennung von {{macOS}{iPadOS}} ist erlaubt und der Take ist bereits transkribiert.

### 4.5 Marken

| Bedienung                    | Funktion                                     |
|------------------------------|----------------------------------------------|
{{| Alt+M oder MK +              |}{| MK + (Tastatur: Alt+M)       |}} Marke am Abspielkopf setzen          |
{{| 1 bis 9                      | Marke auf}{| Tastatur: 1 bis 9            | Marke auf}} Platz 1 bis 9 setzen               |
{{| Shift+1 bis 9                | Zu}{| Tastatur: Shift+1 bis 9      | Zu}} Marke 1 bis 9 springen                    |
{{| Alt+Komma, Alt+Punkt         | Zur}{| MK mit Pfeil (Tastatur: Alt+Komma, Alt+Punkt) | Zur}} vorigen bzw. nächsten Marke              |
| Fähnchen ziehen              | Marke verschieben                            |
| Klick auf die Beschriftung   | Marke benennen                               |
| Doppelklick auf das Fähnchen | Marke löschen (lässt sich rückgängig machen) |

**Marken aus einer Datei:** Enthält eine importierte WAV-Datei Marken, etwa aus einem Aufnahmegerät, setzt die App sie an die passende Stelle und nennt die Anzahl. Widerrufen entfernt zuerst nur die Marken, der Import bleibt.

**Zeitmarken für die Sendeautomation:** Ein Rechtsklick auf das Fähnchen öffnet ein Menü. Unter **Zeitmarke für die Sendeautomation (Cart)** wählen Sie, was an dieser Stelle geschieht, zum Beispiel „Intro endet, Stimme beginnt“ oder „Nächstes Element starten“. Die Marke trägt dann die Kennung als Namen, etwa `INTe`. **Keine Zeitmarke** nimmt sie zurück. Wie die Zeitmarken in die Datei kommen, steht in [Abschnitt 12.8](#k12-8).

### 4.6 Takes je Aufnahmebereich (Take-Liste)

Nehmen Sie dieselbe Stelle mehrmals auf, geht kein Durchgang verloren. Ein Take, den eine neue Aufnahme ganz überdeckt, kommt in die Take-Liste. Teilweise überdeckte Takes werden wie bisher geschnitten. In der Zeitleiste klingt immer nur der zuletzt gewählte Take.

Per Rechtsklick auf den Take öffnen Sie das Untermenü **Takes**. Hinter dem Namen steht die Zahl der Takes, zum Beispiel „Takes (3)“.

- Ganz oben steht mit Haken der Take, der gerade klingt. Darunter folgen die übrigen Takes dieses Aufnahmebereichs.
- Ein Klick auf einen anderen Take tauscht ihn gegen den klingenden aus. Der gewählte Take kommt an seine Aufnahmeposition, der bisherige geht in die Liste. Getauscht wird immer ein ganzer Take.
- **Bewertung** vergibt dem klingenden Take 1 bis 5 Punkte oder **Keine Bewertung**. Die Punkte erscheinen in der Liste als Sterne hinter dem Namen.
- **Andere Takes löschen** löscht die übrigen Takes dieses Aufnahmebereichs aus der Liste. Ihre Dateien gelten danach als unbenutzt (Medienablage, Gruppe UNBENUTZT).

Jede dieser Aktionen lässt sich rückgängig machen. Die Take-Liste wird mit dem Projekt gespeichert. Zeit einfügen und Löschen und nachrücken nehmen die Takes der Liste mit. Spur duplizieren übernimmt nur den klingenden Take. Solange eine Spur eine Take-Liste hat, kann sie nicht zu einer Stereospur zusammengelegt oder getrennt werden. Löschen Sie dazu zuerst die anderen Takes.

Wurde ein kürzerer Take gegen einen längeren getauscht, kann hinter ihm eine Lücke bleiben, weil der längere Take die frühere Aufnahme dort schon geschnitten hatte.

{{## 5 Prompter, Skript-Editor und Kabinenfenster}{## 5 Prompter und Skript-Editor}}

Der Prompter zeigt während der Aufnahme den Sprechtext an und folgt der Stimme. Der Skript-Editor zeigt das Gesprochene als Text an. Dort können Sie Audio schneiden, indem Sie Wörter markieren und löschen.

### 5.1 Prompter

Mit **SKRIPT LADEN** öffnen Sie eine Textdatei im Format .txt, .rtf oder .pdf (PDF nur mit Textebene). {{Sie können die Datei auch in das Fenster ziehen oder den Text mit Cmd+V einfügen.}{Oder Sie tippen auf **EDIT** und fügen den Text ein.}}

Während Sie sprechen, {{hört die Spracherkennung von macOS mit}{hört die Spracherkennung von iPadOS mit}} und führt die aktuelle Zeile nach. {{Wenn Sie mit dem Mausrad scrollen, setzt das Mitlaufen für 8 Sekunden aus.}{Wenn Sie den Text mit zwei Fingern verschieben, setzt das Mitlaufen für 8 Sekunden aus.}} Kann der Prompter der Stimme nicht folgen, etwa weil die Diktierfunktion fehlt, zeigt er einen Hinweis an. {{Ist die Diktierfunktion in macOS ausgeschaltet, sendet macOS den}{Ist die Diktierfunktion in iPadOS ausgeschaltet, sendet iPadOS den}} Mikrofonton zur Erkennung an die Server von Apple, und der Prompter folgt verzögert. {{Ist sie eingeschaltet, erkennt der Mac die Sprache selbst.}{Ist sie eingeschaltet, erkennt das iPad die Sprache selbst.}}

| Bedienung                             | Funktion                                                                                                |
|---------------------------------------|---------------------------------------------------------------------------------------------------------|
| LANG                                  | Sprache der Spracherkennung, unabhängig von der Sprache der App                                         |
| EDIT / FERTIG                          | Text direkt bearbeiten. Die Spracherkennung pausiert so lange.                                          |
| A- / A+, Cmd+Minus / Cmd+Plus / Cmd+0 | Schriftgröße                                                                                            |
| Pfeiltasten                           | Ein Wort vor oder zurück                                                                                |
| Bild auf, Bild ab                     | 20 Wörter vor oder zurück                                                                               |
| Pos1                                  | Zum Textanfang                                                                                          |
| Klick auf ein Wort                    | Das Wort wird zur aktuellen Zeile. Ist der Text an eine Aufnahme gebunden, springt auch die Zeitleiste. |
| AUS TAKE                              | Erzeugt aus dem Transkript einer Aufnahme einen Prompter-Text                                           |

### 5.2 Skript-Editor

Der Skript-Editor zeigt das Transkript aller Sprecher- und O-Ton-Spuren, jede Spur in ihrer Farbe. {{Die Transkription läuft auf dem Mac selbst.}{Die Transkription läuft auf dem iPad selbst, Ihre Aufnahmen werden nirgendwohin geschickt.}} Sie startet, sobald der Skript-Editor eingeblendet ist, und erfasst dann auch jede neue Aufnahme. Ist er ausgeblendet, transkribiert die App nur, wenn eine Funktion den Text braucht (Voice Punch, **AUS TAKE** im Prompter) oder wenn unter Einstellungen \> Allgemein „Aufnahmen automatisch transkribieren“ eingeschaltet ist. Bringt ein importiertes Projekt schon ein Transkript mit ([Abschnitt 3.5](#k3-5)), öffnet sich der Skript-Editor von selbst.

{{}{**Sprachmodell laden:** Zum Transkribieren braucht die App ein Sprachmodell. Beim ersten Mal fragt sie „Sprachmodell laden?“. **Laden** holt etwa 720 MB aus dem Internet, einmalig und am besten im WLAN. Sie können dabei weiterarbeiten, und das Laden läuft auch weiter, wenn Sie die App wechseln. Danach arbeitet die Transkription ohne Internet.

}}**Importierte Interviews:** Eine importierte Audiodatei hat zunächst „Keine Rolle“, außer ihr Name enthält ein Kürzel wie „OT“. Ohne Rolle bekommt sie keinen Text. Wählen Sie an der Rollentaste im Spurkopf **O-Ton**, dann wird die Spur transkribiert ([Abschnitt 7.1](#k7-1)). Spuren mit anderen Rollen, etwa Musik, Effekte oder Atmo, bekommen keinen Text.

- **Transkribieren** erscheint, solange noch kein Text vorhanden ist. Fehlt der Text nur bei einzelnen Takes, heißt der Knopf **Fehlende transkribieren**.
- Ein Klick auf ein Wort setzt den Abspielkopf in die Pause davor.
- **Audio schneiden:** {{Wörter durch Ziehen markieren und Entf drücken.}{Wörter durch Ziehen markieren, lange auf die Markierung tippen und **Löschen** wählen.}} Die App schneidet das Audio heraus, legt die Schnitte in die nächsten Pausen und schließt die Lücke. Der Vorgang lässt sich in einem Schritt rückgängig machen. Geschnitten wird nur auf den Sprachspuren (Sprecher, O-Ton), auch bei **Füllwörter entfernen**. Musik, Atmo und Effekte laufen ohne Schnitt durch; ihre Automation mit den Ducks des AUTO MIX, die Gruppen- und AUX-Kurven, Marken und Kapitel rücken mit dem Gesprochenen. In einem Projekt mit Video bleibt die Lücke stehen, damit der Ton beim Bild bleibt.
- **Sätze verschieben:** {{Wörter markieren und Cmd+X drücken (Cmd+C kopiert nur). Dann auf das Wort klicken, vor dem sie stehen sollen, und Cmd+V drücken.}{Wörter markieren, lange darauf tippen und **Ausschneiden** wählen (**Kopieren** lässt sie stehen). Dann lange auf das Wort tippen, vor dem sie stehen sollen, und **Einfügen** wählen.}} Text und Ton wandern zusammen, die Sprachspuren schaffen an dieser Stelle Platz, Musik und Atmo laufen ohne Schnitt durch. Mit dem Satz wandern auch die Absenkung der Musik, die Automation und die Marken und Kapitel an dieser Stelle. In einem Projekt mit Video ist Einfügen im Text gesperrt; fügen Sie dort in der Zeitleiste ein.
- **Wort korrigieren:** Doppelklick auf das Wort, Text ändern, Return drücken. Dabei ändert sich nur der Text, nicht das Audio.
- **Sprecher erkennen:** Sind auf einer Spur mehrere Personen zu hören, klicken Sie auf **Sprecher** und wählen **Sprecher erkennen**, dann die Anzahl von 2 bis 6 oder **Anzahl unbekannt**. Bei mehreren Spuren mit Text wählen Sie zuerst die Spur. {{Die Erkennung läuft auf dem Mac selbst.}{Die Erkennung läuft auf dem iPad selbst.}} Danach steht am Text, wer spricht, zum Beispiel „Sprecher 1“. Klingen zwei Stimmen ähnlich, geben Sie die genaue Anzahl an.
- **Namen ändern:** Auf den Namen klicken, den neuen Namen eintippen, Return drücken. Der Name ändert sich überall im Projekt. Zwei Sprecher mit demselben Namen gelten als eine Person.
- **Sprecher zuordnen:** Wörter markieren, per Rechtsklick **Sprecher zuordnen** und dann einen Namen oder **Neuer Sprecher** wählen. So berichtigen Sie Stellen, an denen die Erkennung falsch lag.
- **Jeden Sprecher auf eine eigene Spur legen** (Taste **Sprecher**) teilt die Spur nach Personen auf. Die neuen Spuren heißen wie die Sprecher und übernehmen die Einstellungen der Spur. An der Position in der Zeitleiste ändert sich nichts. **Sprechernamen entfernen** nimmt die Namen auf dieser Spur wieder weg.
- Ist der Skript-Editor schmal, ist die Taste **Sprecher** ausgeblendet. Das Menü erreichen Sie dann per Rechtsklick in den Text.
- **Füllwörter entfernen** sucht Füllwörter wie „äh“, **Textsuche** findet Stellen im Transkript.
- **TEXT EXPORT** speichert das Transkript oder Untertitel (SRT, VTT, TXT, JSON).
- **Beep** und **Stimme verfremden:** Wörter markieren und per Rechtsklick wählen ([Abschnitt 6.14](#k6-14)).

Die Wortzeiten eignen sich zur Orientierung. Für sehr genaue Schnitte sollten Sie das Ergebnis abhören.

{{### 5.3 Kabinenfenster

Das Kabinenfenster (Fenster \> Kabinenfenster, Cmd+Shift+B) ist für einen Monitor in der Sprecherkabine gedacht, der per HDMI angeschlossen ist. Es zeigt links den Prompter und rechts das Bild mit Timecode. Während der Aufnahme erscheint ein roter Rahmen, im Vorlauf wird der Timecode rot. Der Prompter im Kabinenfenster läuft synchron zum Prompter im Hauptfenster. Ist ein zweiter Bildschirm angeschlossen, öffnet sich das Fenster dort im Vollbild.

}{}}## 6 Bearbeiten in der Zeitleiste

Die Zeitleiste zeigt alle Spuren und ist im Hauptfenster immer zu sehen. Mehr Platz bekommt sie, wenn Sie die Bereiche darüber ausblenden oder den Trenner nach oben ziehen ([Abschnitt 2.2](#k2-2)). Hier schneiden, verschieben und blenden Sie die Takes.

### 6.1 Takes bearbeiten

{{Die obere und die untere Hälfte eines Takes reagieren unterschiedlich:

| Bereich                  | Ziehen bewirkt                                              |
|--------------------------|-------------------------------------------------------------|
| Untere Hälfte            | Take verschieben                                            |
| Obere Hälfte             | Gelben Auswahlbereich im Take markieren                     |
| Linke oder rechte Kante  | Take kürzen oder verlängern (Trimmen)                       |
| Blendengriff an der Ecke | Ein- oder Ausblendung einstellen                            |
| Freie Fläche einer Spur  | Zeitbereich über Spuren aufziehen ([Abschnitt 6.3](#k6-3)) |

- Cmd+Klick fügt Takes zur Auswahl hinzu, Cmd+A wählt alle Takes.
}{**Ziehen** verschiebt einen Take, egal wo Sie ihn anfassen, auch auf eine andere Spur. **Antippen** wählt ihn aus und zeigt seine Griffe:

| Griff am angetippten Take | Wirkung |
|---------------------------|---------|
| Balken an der linken oder rechten Kante ziehen | Take kürzen oder verlängern (Trimmen) |
| Runder Punkt neben der Kante ziehen | Ein- oder Ausblendung einstellen |
| Taste mit der dB-Zahl antippen | Clip-Gain einstellen ([Abschnitt 6.8](#k6-8)) |
| **M** antippen | Take stummschalten |
| **X** antippen | Take löschen |
| In der oberen Hälfte ziehen | Gelben Auswahlbereich im Take markieren |

Ist ein Take sehr flach oder schmal, passen nicht alle Tasten hinein. Zoomen Sie dann mit zwei Fingern auf, oder tippen Sie lange auf den Take: Das Menü enthält alle Befehle. Ein Zug auf der freien Fläche einer Spur zieht einen Zeitbereich auf ([Abschnitt 6.3](#k6-3)).

- Mehrere Takes wählen Sie mit angeschlossener Tastatur aus: Cmd halten und die Takes antippen. Bearbeiten \> **Alles auswählen** wählt alle Takes.
}}- Mit gedrückter Control- oder Shift-Taste wechselt ein gezogener Take nur die Spur, die Zeitposition bleibt unverändert. Im Lineal erscheint dabei „ZEIT GESPERRT“.
- Beim Ziehen rastet der Take am Raster ein ([Abschnitt 6.5](#k6-5)). Mit gedrückter Alt-Taste wird nicht eingerastet.
- Cmd+Pfeil nach oben oder unten verschiebt den Take auf die Nachbarspur, mit Shift entsteht eine Kopie.
- Pfeil links oder rechts verschiebt die Auswahl um ein Bild, mit Shift um eine Sekunde.
- Ein Take mit gesperrter Position lässt sich nicht verschieben ([Abschnitt 6.6](#k6-6)).

{{### 6.2 Schneiden, Löschen, Kopieren

}{### 6.2 Schneiden, Löschen, Kopieren

Mit dem Finger tippen Sie lange auf einen Take: **Hier teilen** teilt an dieser Stelle, dazu kommen Löschen, Stummschalten und die übrigen Befehle. Ausschneiden, Kopieren, Einfügen und Löschen stehen auch im Hauptmenü unter **Bearbeiten**. Mit angeschlossener Tastatur gelten diese Tasten:

}}| Befehl                                                    | Tastenkombination   |
|-----------------------------------------------------------|---------------------|
| Am Abspielkopf teilen oder Auswahlbereich herausschneiden | Cmd+E               |
| Ausschneiden                                              | Cmd+X               |
| Kopieren, Einfügen                                        | Cmd+C, Cmd+V        |
| Löschen                                                   | Entf oder Rücktaste |
| Duplizieren                                               | Cmd+D               |
| Take stummschalten                                        | M                   |
| AutoCut (Stille herausschneiden)                          | S                   |
| Anfang bis zum Abspielkopf kürzen, Ende ab dem Abspielkopf kürzen | Q, W |
| Auswahl in Ablage 1 bis 9 legen ([Abschnitt 6.11](#k6-11)) | Cmd+Alt+1 bis 9 |
| Widerrufen, Wiederholen                                   | Cmd+Z, Cmd+Shift+Z  |

- **Kopieren** und **Ausschneiden** wirken auf einen Zeitbereich, wenn einer gewählt ist, sonst auf alle ausgewählten Takes. Von einem Zeitbereich wird nur das Stück im Bereich übernommen. Mehrere Takes behalten ihre Lage zueinander, auch über mehrere Spuren.
- **Ausschneiden** und **Löschen** entfernen das Stück im Zeitbereich. Die Lücke bleibt stehen, nichts rückt nach. Ist kein Zeitbereich gewählt, {{löscht Entf die ausgewählten Takes.}{löscht der Befehl die ausgewählten Takes.}}
- **Einfügen** setzt den Inhalt am Anfang des gewählten Zeitbereichs ein, sonst am Abspielkopf. Zielspur ist die oberste Spur des Zeitbereichs, sonst die ausgewählte Spur, sonst die Spur des ausgewählten Takes. Inhalte von mehreren Spuren belegen die sichtbaren Spuren darunter in derselben Reihenfolge. Eingefügtes überschreibt, was darunter liegt. Reichen die Spuren nicht aus, meldet die App „Unter der Zielspur sind nicht genug Spuren zum Einfügen“.
- **Q** kürzt den Take vom Anfang bis zum Abspielkopf, **W** vom Abspielkopf bis zum Ende. Beide wirken auf ausgewählte Takes unter dem Abspielkopf, sonst auf den Take unter dem Abspielkopf in jeder ausgewählten Spur. Ohne Shuffle bleibt die Lücke, mit Shuffle rückt die Spur nach ([Abschnitt 6.3](#k6-3)).

Geteilte Stücke erhalten fortlaufende Namen, zum Beispiel „Take 3-01“ und „Take 3-02“.

{{Der Rechtsklick auf einen Take bietet unter anderem:}{Langes Tippen auf einen Take bietet unter anderem:}} **Umbenennen ...**, **Audio ersetzen...**, **Region als Datei exportieren...** ([Abschnitt 12.10](#k12-10)), **Stummschalten**, **Stille entfernen (AutoCut)**, **Auswahl entfernen**, **Nur Auswahl behalten**, **Blende / Crossfade (F)**, **Hier teilen**, **Dehnen scharf schalten - dann Kante ziehen**, die Clip-Gain-Befehle ([Abschnitt 6.8](#k6-8)), **Beep** und **Stimme verfremden** ([Abschnitt 6.14](#k6-14)), **Takes** ([Abschnitt 4.6](#k4-6)), **Spot...**, **Zur Originalzeit verschieben**, **Feldrekorder-Kanäle suchen...**, **Position sperren**, **Sync-Punkt hier setzen**, die Blendenformen, **Take verschieben**, **Take kopieren** und **Löschen**. Ein Rechtsklick auf eine leere Stelle bietet „Audio hier einfügen ...“.

### 6.3 Zeitbereich über mehrere Spuren

Ziehen Sie auf einer freien Stelle einer Spur, entsteht ein Zeitbereich. Ziehen Sie dabei nach oben oder unten über weitere Spuren, gilt der Bereich für alle diese Spuren. Den gelben Auswahlbereich in einem Take können Sie ebenfalls über andere Spuren ziehen. Er wird dann zum Zeitbereich über Spuren. Der Bereich erscheint gelb über die ganze Spurhöhe.

- Ein kurzer Klick ohne Ziehen setzt nur den Abspielkopf.
{{- Shift+Klick erweitert den Bereich bis zur angeklickten Stelle und Spur.
}{}}- Jeder andere Klick hebt den Bereich auf.
- Ausgeblendete Spuren gehören nicht zum Bereich.
- Anfang und Ende rasten am Raster ein, mit Alt nicht.

Ein Rechtsklick in den Bereich öffnet ein Menü mit **Ausschneiden**, **Kopieren**, **Löschen**, **Löschen und nachrücken** und **Zeit einfügen**. Dieselben Befehle stehen im Menü Bearbeiten.

**Löschen und nachrücken** entfernt den Zeitbereich aus dem ganzen Projekt. Alles dahinter rückt nach vorn, auf allen Spuren, auch wenn der Bereich nur über einige Spuren gezogen wurde. Mit verschoben werden Takes, Automationskurven von Spuren, Gruppen, AUX-Bussen, Master und VCAs{{, Plugin-Automation,}{,}} Marken und Kapitel. Eine Marke innerhalb des entfernten Bereichs wandert an seinen Anfang.

**Zeit einfügen** ist das Gegenstück. An der Anfangskante des Bereichs wird Stille in der Länge des Bereichs eingefügt, ebenfalls für das ganze Projekt. Takes, die über die Anfangskante reichen, werden dort geteilt, der rechte Teil rückt nach hinten. Automation, Marken, Kapitel und die Takes der Take-Liste rücken mit.

Beide Befehle sind je ein Undo-Schritt. Das Video rückt nicht mit, darauf weist die App hin. Liegen hinter der Anfangskante Takes mit gesperrter Position, führt die App den Befehl nicht aus und meldet „... gesperrte Regionen würden wandern - zuerst entsperren“. Ist kein Bereich gewählt, meldet sie „Zuerst einen Zeitbereich auswählen - über die Spuren ziehen“. Ein gelber Auswahlbereich innerhalb eines Takes zählt ebenfalls als Zeitbereich.

**Shuffle:** Der Knopf **SHUFFLE** in der Transportleiste neben dem Rasterknopf schaltet den Bearbeitungsmodus Shuffle ein und aus, ebenso Bearbeiten \> **Shuffle**. Ist er an, ist die Schrift blau. Im Modus Shuffle schließen **Löschen** und **Ausschneiden** die Lücke, **Einfügen** schafft Platz, und **Q** und **W** kürzen ohne Lücke. Anders als bei **Löschen und nachrücken** rücken nur die betroffenen Spuren nach: bei einem Zeitbereich seine Spuren, bei ausgewählten Takes deren Spuren. Alle anderen Spuren, Marken, Kapitel, Gruppen und AUX-Busse bleiben stehen. Beim Einfügen rücken alle Zielspuren um die Länge des Kopierten, damit sie zueinander synchron bleiben. Ein gesperrter Take hinter der Bearbeitung verhindert das Nachrücken seiner Spur. In einem Projekt mit Video rückt das Bild nicht mit, die App weist darauf hin. Jeder Befehl ist ein Undo-Schritt. Die Einstellung wird mit dem Projekt gespeichert.

### 6.4 Menü Bearbeiten und Undo-Verlauf

{{Das Menü **Bearbeiten** in der Menüleiste enthält dieselben Befehle wie die Tasten. Menü und Tasten lösen dieselbe Funktion aus.}{Das Menü **Bearbeiten** öffnen Sie im Hauptmenü (drei Striche links oben).}}

- **Widerrufen** und **Wiederholen** nennen den Schritt, um den es geht, zum Beispiel „Widerrufen: Region verschieben“. Schritte ohne eigenen Namen heißen „Bearbeitung“.
- **Undo-Verlauf** listet die Schritte nummeriert auf, den neuesten oben. Ein Klick auf einen Eintrag nimmt alle Schritte bis einschließlich diesem zurück. Darunter stehen unter „{{Widerrufen - Klick wiederholt}{Widerrufen - Antippen wiederholt}}“ die zurückgenommenen Schritte. Ein Klick stellt sie bis zu diesem Eintrag wieder her.
- **Ausschneiden**, **Kopieren**, **Einfügen** und **Löschen** wirken wie in [Abschnitt 6.2](#k6-2) beschrieben. **Einfügen** ist grau, solange nichts kopiert wurde.
- **Löschen und nachrücken** und **Zeit einfügen** sind nur bei gewähltem Zeitbereich aktiv ([Abschnitt 6.3](#k6-3)).
- **Alles auswählen** wählt alle Takes.
- **Spot...**, **Position sperren** und **Sync-Punkt am Abspielkopf setzen** wirken auf den ausgewählten Take ([Abschnitt 6.6](#k6-6)).
- **Am Raster einrasten** schaltet das Raster ein und aus ([Abschnitt 6.5](#k6-5)).
- **Beep**, **Stimme verfremden** und **Wörter durch Beep ersetzen ...** ersetzen Stellen durch einen Piepton oder eine verfremdete Stimme ([Abschnitt 6.14](#k6-14)).
- **Shuffle** schaltet den Bearbeitungsmodus Shuffle ein und aus ([Abschnitt 6.3](#k6-3)).
- **Schnitt vorhören** spielt bis zum gewählten Bereich, überspringt ihn und spielt weiter ([Abschnitt 6.15](#k6-15)).
- **Regionen gruppieren** und **Gruppe auflösen** fassen die ausgewählten Regionen zusammen bzw. trennen sie wieder ([Abschnitt 6.15](#k6-15)).

### 6.5 Raster und Einrasten

{{In der Transportleiste hinter den Zoom-Wippschaltern sitzt der Rasterknopf.}{In der unteren Reihe der Transportleiste sitzt der Rasterknopf.}} Er zeigt den Rasterwert: **FRM** für ein Bild, **SEC** für eine Sekunde, **10 S** für zehn Sekunden, **MIN** für eine Minute. Ist das Raster eingeschaltet, ist die Schrift blau, sonst grau. Ein Klick öffnet das Menü:

| Eintrag                                           | Wirkung |
|---------------------------------------------------|---------|
| Einrasten                                         | Raster ein oder aus |
| 1 Bild (25), 1 Sekunde, 10 Sekunden, 1 Minute     | Rasterwert. Verschieben, Trimmen, Zeitbereiche, Abspielkopf, Marken, Blenden und Kurvenpunkte rasten auf diesen Wert ein. Die Zahl hinter „Bild“ ist die Bildrate des Projekts. Die Wahl schaltet das Raster zugleich ein. |
| An Regionen und Marken einrasten                  | Der Magnet: Regionskanten, Marken, Bereichsgrenzen und der Abspielkopf ziehen an, wenn sie in der Nähe sind, auch bei ausgeschaltetem Raster. |
| Relatives Raster (Abstand zum Raster halten)      | Beim Verschieben springt eine Region in Rasterschritten und behält ihren Abstand zum Raster. |

Ab Werk ist das Raster aus und der Magnet an. Mit gedrückter Alt-Taste ziehen Sie frei. Beim Dehnen ist es umgekehrt: Die Kante läuft frei, mit Alt rastet sie ein. Hat ein Take einen Sync-Punkt, rastet beim Verschieben der Sync-Punkt ein und nicht der Anfang des Takes. Die Einstellung wird mit dem Projekt gespeichert; Projekte aus früheren Versionen verhalten sich wie bisher.

### 6.6 Spot, Position sperren, Sync-Punkt und Originalzeit

**Per Spot platzieren:** Mit Rechtsklick auf den Take und **Spot...** oder über Bearbeiten \> **Spot...** öffnen Sie das Fenster „Region per Spot platzieren“. Geben Sie unter **Start** die neue Position im Format des Positionszählers ein und bestätigen Sie mit **OK**. Hat der Take einen Sync-Punkt, gibt es zusätzlich das Feld **Sync-Punkt**. Ändern Sie dieses Feld, liegt danach der Sync-Punkt an der eingegebenen Zeit. Der so platzierte Take überschreibt, was an der neuen Stelle darunter liegt.

**Originalzeit (BWF-Zeitstempel):** Eine importierte WAV- oder BWF-Datei mit Zeitstempel merkt sich die Tageszeit, zu der ihr erstes Sample aufgenommen wurde. Abgelegt wird die Datei wie bisher am Abspielkopf.

- Das Fenster „Region per Spot platzieren“ zeigt dann „Originalzeitstempel:“ mit der Zeit. Der Knopf **Originalzeit** legt den Take dorthin.
- Im Rechtsklick-Menü des Takes erscheint **Zur Originalzeit verschieben**.
- Die Lage wird über den Startzeitcode des Projekts berechnet (Knopf **PROJEKT...**, [Abschnitt 15.3](#k15-3)). Liegt der Zeitstempel vor dem Projektanfang, meldet die App „Der Originalzeitstempel liegt vor dem Projektanfang.“, und der Eintrag ist grau.

**Position sperren:** **Position sperren** im Rechtsklick-Menü oder im Menü Bearbeiten sperrt die zeitliche Lage des Takes. Vor dem Namen erscheint ein Schloss. Ein gesperrter Take lässt sich nicht ziehen, nicht mit den Pfeiltasten verschieben, nicht per Spot platzieren und nicht zur Originalzeit verschieben. Löschen und nachrücken, Zeit einfügen und Reconform werden nicht ausgeführt, solange gesperrte Takes wandern müssten. Ein erneuter Klick auf **Position sperren** hebt die Sperre auf. Sind mehrere Takes ausgewählt und einer davon ist frei, sperrt der Befehl im Menü Bearbeiten alle. Sind alle gesperrt, gibt er alle frei.

**Sync-Punkt:** Der Sync-Punkt markiert eine bestimmte Stelle im Take, zum Beispiel den Einsatz eines Worts. Setzen Sie ihn per Rechtsklick an der gewünschten Stelle mit **Sync-Punkt hier setzen** oder über Bearbeiten \> **Sync-Punkt am Abspielkopf setzen**. Im zweiten Fall muss der Abspielkopf im Take liegen. Der Sync-Punkt erscheint als senkrechte Linie mit einem Dreieck am oberen Rand. Er bleibt an seiner Stelle im Ton, auch wenn Sie den Take trimmen. Entfernen können Sie ihn per Rechtsklick mit **Sync-Punkt entfernen**.

Spot, Sperren und Sync-Punkt lassen sich rückgängig machen und werden mit dem Projekt gespeichert.

### 6.7 Blenden und Crossfades

{{- **Taste F:** Markieren Sie am Anfang oder Ende eines Takes einen Bereich und drücken Sie F. Es entsteht eine Blende. Liegt die Markierung über der Grenze zweier Takes, entsteht ein Crossfade.}{- **Am Take:** Tippen Sie den Take an und ziehen Sie den runden Punkt neben der Kante nach innen. Es entsteht eine Blende.
- **Aus einer Markierung:** Markieren Sie am Anfang oder Ende eines Takes einen Bereich, tippen Sie lange darauf und wählen Sie **Blende / Crossfade (F)**. Liegt die Markierung über der Grenze zweier Takes, entsteht ein Crossfade.}}
- **Überlappen:** Wird ein Take über einen anderen gezogen, entsteht über der Überlappung automatisch ein Crossfade. Liegt er vollständig innerhalb eines anderen Takes, erhalten beide Kanten einen Crossfade von 50 ms. Diese Funktion schalten Sie unter Einstellungen \> Crossfade bei Überlappung ab. Der gezogene Take überschreibt dann den darunterliegenden.
{{- Die Länge eines Crossfades ändern Sie durch Ziehen an den Kanten des Crossfade-Kästchens.}{- Die Länge eines Crossfades ändern Sie, indem Sie einen der beiden Takes antippen und dann an den Kanten des Crossfade-Kästchens ziehen.}}
- **Blendenform:** Hat ein Take eine Blende, wählen Sie per Rechtsklick unter **Form der Einblendung** bzw. **Form der Ausblendung** die Kurve: **Standard**, **Linear**, **Konstante Leistung**, **Exponentiell** oder **Logarithmisch**. Bei einem Crossfade gilt die Form für beide Seiten. Wiedergabe und Export verwenden dieselbe Form, und die Zeitleiste zeichnet sie so.

### 6.8 Clip-Gain

{{Unten links in jedem Take sitzt ein kleiner Regler. Ziehen nach oben oder unten macht den ganzen Take lauter oder leiser, mit Shift in feinen Schritten. Ein Doppelklick setzt die Korrektur zurück.}{Tippen Sie den Take an und dann auf die Taste mit der dB-Zahl. Im Fenster, das sich öffnet, machen Sie den ganzen Take lauter oder leiser oder setzen die Korrektur zurück.}}

{{Auf der Clip-Gain-Linie im Take setzen Sie per Klick Punkte,}{Mit **Linie bearbeiten** im selben Fenster geben Sie die Clip-Gain-Linie frei: Sie setzen durch Antippen Punkte,}} ziehen sie auf den gewünschten Pegel und löschen sie per Doppelklick. So lassen sich einzelne Wörter lauter oder leiser machen. Die Linie des AUTO MIX und Ihre eigene Korrektur liegen als zwei Ebenen übereinander. Per Rechtsklick auf den Take setzt **Clip-Gain-Korrektur zurücksetzen** Ihre eigene Korrektur zurück, **Clip-Gain des AUTO MIX entfernen** entfernt die Ebene des AUTO MIX.

**Clip-Gain normalisieren:** Per Rechtsklick und **Clip-Gain normalisieren...** bringen Sie einen Take auf einen Zielwert.

1.  **Methode** wählen: **Spitze (dBFS)** oder **Lautheit (LUFS)**.
2.  Unter **Ziel** den Wert zwischen -60 und 0 eingeben. Vorgeschlagen werden -1 dBFS bzw. -23 LUFS. Danach schlägt das Fenster den zuletzt verwendeten Wert vor.
3.  Gehört der angeklickte Take zu einer Auswahl mehrerer Takes, wirkt der Befehl auf alle. Unter **Modus** wählen Sie dann **Jede Region einzeln** oder **Alle Regionen gemeinsam**. Gemeinsam ändert alle Takes um denselben Betrag, ihr Lautstärkeverhältnis bleibt erhalten.
4.  Mit **OK** bestätigen.

Gemessen wird der Take so, wie er vor Kanalzug und Fader klingt, also samt Clip-Gain-Linie. Blenden zählen nicht mit. Das Ergebnis wird als eigene Korrektur geschrieben, steht danach am Regler und lässt sich rückgängig machen oder mit **Clip-Gain-Korrektur zurücksetzen** entfernen. Der AUTO MIX lässt sie stehen. Stille oder für eine Lautheitsmessung zu kurze Takes werden übersprungen. Reicht der Spielraum der Clip-Gain-Linie nicht aus, meldet die App „durch den Clip-Gain-Bereich begrenzt“.

Das Menü erscheint nur in der Wellenform-Ansicht der Spur. In der Ansicht Volume bietet der Rechtsklick nur das Zurücksetzen der Automation.

### 6.9 Spuren duplizieren, ausblenden, inaktiv schalten, Spurhöhe

Die folgenden Befehle finden Sie per Rechtsklick auf den Spurkopf.

- **Spur duplizieren** legt direkt unter der Spur eine Kopie mit allen Einstellungen und allen Takes an. Die Kopie heißt wie das Original mit „.dup“ am Ende. Die Take-Liste wird nicht mitkopiert.
- **Inaktiv schalten** macht die Spur stumm, bei der Wiedergabe, im Export und im AUTO MIX. Sie wird abgedunkelt und trägt die Aufschrift „INAKTIV“. Eine inaktive Spur kann nicht scharf geschaltet werden. **Aktiv schalten** macht das rückgängig. Beides lässt sich auch {{mit Cmd+Z}{mit Widerrufen}} zurücknehmen.
- **Spur ausblenden** nimmt die Spur aus der Zeitleiste. Sie klingt weiter. Unter der Spur davor zeigt eine blaue Linie, dass dort eine Spur ausgeblendet ist. **Alle Spuren zeigen** blendet sie wieder ein. In Klammern steht, wie viele Spuren ausgeblendet sind.
- **Spurhöhe** stellt die Höhe dieser einen Spur ein: **Klein**, **Mittel**, **Groß** oder **Sehr groß**. **Gemeinsame Höhe** folgt wieder der Höhe aller Spuren ([Abschnitt 6.10](#k6-10)).

Ausblenden und Spurhöhe ändern nur die Ansicht und sind keine Undo-Schritte. Alle vier Einstellungen werden mit dem Projekt gespeichert.

### 6.10 Zoom und Ansicht

| Funktion                | Bedienung                                                                   |
|-------------------------|-----------------------------------------------------------------------------|
{{| Zeitachse zoomen        | Wippschalter links in der Transportleiste, Cmd+= und Cmd+Minus, Cmd+Mausrad |
| Ganzes Projekt anzeigen | Taste 0                                                                     |
| Auf die Auswahl zoomen  | Taste Z                                                                     |
| Spurhöhe aller Spuren   | Zweiter Wippschalter, Control+Alt+Pfeil nach oben/unten, Alt+Mausrad        |
| Höhe einer Spur         | Rechtsklick auf den Spurkopf, Spurhöhe                                      |
| Wellenform vergrößern   | Cmd+Alt+Pfeil nach oben/unten, Shift+Alt+Mausrad                            |
| Zum Anfang, zum Ende    | Return, Ende                                                                |
| Spulen                  | Komma, Punkt (je 1 Sekunde)                                                 |

}{| Zeitachse zoomen        | Zwei Finger waagerecht auf- oder zuziehen (Tastatur: Cmd+= und Cmd+Minus)   |
| Ganzes Projekt anzeigen | Ansicht \> Ganzes Projekt zeigen (Tastatur: 0)                              |
| Auf die Auswahl zoomen  | Ansicht \> Auf Auswahl zoomen (Tastatur: Z)                                 |
| Spurhöhe aller Spuren   | Zwei Finger senkrecht auf- oder zuziehen                                    |
| Höhe einer Spur         | Lange auf den Spurkopf tippen, Spurhöhe                                     |
| Scrollen                | Mit zwei Fingern verschieben                                                |
| Zum Anfang, zum Ende    | Tasten \|\<\< und \>\>\| in der Transportleiste                              |

**Mehr Spuren auf einen Blick:** Ziehen Sie den Trenner über der Zeitleiste ganz nach unten, werden die Spuren flacher, statt aus dem Bild zu fallen.

}}Unter den Spuren steht ab Werk die Bahn **Lautheitsverlauf**, die zeigt, wie laut die fertige Mischung über die Zeit ist ([Abschnitt 12.12](#k12-12)).

### 6.11 Medienablage

**MEDIA** in der Kopfleiste öffnet die Medienablage (Medienliste). Sie enthält das gesamte Material des Projekts in den Gruppen IMPORTIERT, VIDEOTON, AUFNAHMEN und UNBENUTZT.

- **IMPORT** {{holt Dateien in die Ablage}{holt eine Datei in die Ablage}}, aber noch nicht auf eine Spur. Mögliche Formate sind WAV, BWF, AIFF, FLAC, OGG, MP3, M4A, AAC und CAF. Importierte Dateien behalten ihren Originalnamen.
{{- **Vorhören:** Mauszeiger kurz auf einer Zeile ruhen lassen oder die Pfeiltasten benutzen. Die Leertaste startet und stoppt, Esc beendet.}{- **Vorhören:** Eine Zeile antippen. Noch einmal antippen hält an.}}
- **Platzieren:** Ein Doppelklick legt die Datei am Abspielkopf auf die ausgewählte Spur. {{Alternativ ziehen Sie die Datei in die Zeitleiste.}{Oder Sie ziehen die Datei mit dem Finger zur Seite und dann auf eine Spur. Senkrechtes Wischen rollt die Liste.}}
- Regionen stehen eingerückt unter ihrer Datei. Ein Klick zeigt die Region in der Zeitleiste, beim Ziehen wird nur diese Region abgelegt.
- **Per Rechtsklick:** Auf die ausgewählte Spur importieren{{, Im Finder zeigen,}{,}} Aus der Medienliste entfernen, Unbenutzte entfernen.

**Ablage 1 bis 9 und Favoriten:** {{Cmd+Alt+1 bis 9 (auch Bearbeiten \> **Auswahl in die Ablage legen**) legt die Auswahl}{Bearbeiten \> **Auswahl in die Ablage legen** (Tastatur: Cmd+Alt+1 bis 9) legt die Auswahl}} der Zeitleiste als Kopie in die Ablage 1 bis 9, genau wie Kopieren: eine Region, mehrere Regionen oder einen Zeitbereich über mehrere Spuren. Das Original bleibt, die Zwischenablage auch. Die Ablagen stehen oben in der Medienablage. Ein Doppelklick fügt den Eintrag am Abspielkopf ab der ausgewählten Spur ein und folgt dabei dem Schalter **SHUFFLE** wie Einfügen; Widerrufen nimmt es in einem Schritt zurück. Per Rechtsklick: Am Abspielkopf einfügen, Umbenennen, Zu den Favoriten, Aus der Ablage entfernen. Ein Rechtsklick auf die Überschrift benennt die Gruppe um. Gespeichert wird nur der Ausschnitt, mit Name, Pegel, Blenden, Clip-Gain-Korrektur und Text, und zwar im Projekt. **FAVORITEN** stehen in jedem Projekt zur Verfügung; ein entfernter Favorit nimmt seine Dateien mit. Ablage-Einträge lassen sich nicht in die Zeitleiste ziehen.

{{Ohne die Ablage geht es auch so: Spur auswählen und die Taste I drücken. Die gewählte Datei wird am Abspielkopf eingefügt.}{Ohne die Ablage geht es auch so: Im Spurkopf auf **IMPORT** tippen. Die gewählte Datei kommt am Abspielkopf auf diese Spur.}}

### 6.12 Feldrekorder-Kanäle suchen

Bei Reportagen und Dokumentationen nimmt oft ein Feldrekorder neben der Kamera auf, etwa Ansteckmikrofone und Angel als Mehrkanal-BWF. voyzSESSION PRO findet die passenden Kanäle zu einem Take über den BWF-Zeitstempel und legt sie als eigene Spuren an.

1.  Rechtsklick auf den Take und **Feldrekorder-Kanäle suchen...** wählen. Der Eintrag erscheint nur bei Takes mit BWF-Zeitstempel ([Abschnitt 6.6](#k6-6)). Bei gedehnten Takes ist er grau.
2.  Im Fenster „Ordner mit den Feldrekorder-Dateien wählen“ den Ordner angeben. Die App durchsucht ihn samt Unterordnern im Hintergrund. Die Suche lässt sich abbrechen.
3.  Gefunden werden WAV- und BWF-Dateien, deren Aufnahmezeit mindestens die Hälfte des Takes abdeckt. Das Fenster „Feldrekorder-Kanäle“ zeigt je Datei den Namen mit Band, Szene und Take, darunter je Kanal einen Haken mit dem Kanalnamen aus der Datei. Fehlt ein Name, steht dort „Datei Kanal 1“ usw.
4.  Gewünschte Kanäle anhaken und **Spuren anlegen** klicken.

Jeder gewählte Kanal wird eine Monospur direkt unter der Spur des Takes. Ihre Region deckt genau den Zeitraum des Takes ab und liegt sample-genau auf ihm. Der Ton wird mit dem Projekt gespeichert. Das Ganze ist ein Undo-Schritt. Dateien mit einer anderen Abtastrate als das Projekt werden mit einer Meldung ausgelassen. Findet die App keine passende Datei, meldet sie „Keine Feldrekorder-Datei deckt diese Region ab“.

### 6.13 Reconform: Projekt an einen geänderten Schnitt anpassen

Ändert sich der Bildschnitt, nachdem Sie schon aufgenommen haben, passt Reconform das Projekt an die neue Fassung an. Dazu brauchen Sie die Bild-EDL der alten und der neuen Fassung im Format CMX3600.

1.  Datei \> **Reconform...** wählen.
2.  Zuerst die alte Bild-EDL wählen, dann die neue.
3.  Das Fenster „Reconform“ fasst die Änderungen zusammen: wie viele Bildereignisse beide Fassungen haben, wie viele Abschnitte wandern und wie viele davon die Reihenfolge ändern, wie viel aus dem Schnitt entfernt wurde und wie viele Stellen neu sind.
4.  **Anwenden** klicken oder mit **Abbrechen** ohne Änderung schließen.

Zugeordnet wird über das Quellmaterial: Band, Clipname und Quell-Timecode. Gekürzte, verlängerte, gelöschte, eingefügte und umgestellte Szenen werden deshalb gleich behandelt.

- Takes, Automation aller Spuren und Busse, Marken und Kapitel wandern mit ihrem Bild an die neue Stelle.
- Takes, die über einer geänderten Schnittstelle liegen, werden dort geteilt.
- Material in Abschnitten, die aus dem Schnitt entfernt wurden, wird entfernt.
- Jede neue Stelle im Schnitt bekommt eine Marke „Neu im Schnitt“. Dort muss neu gesprochen werden.
- Ton aus dem Schnitt, also der Videoton und Spuren aus der Videodatei, wird nicht verschoben. Laden Sie danach die neue Fassung des Videos, dann wird ihr Ton neu geholt.

Danach meldet die App, wie viele Regionen verschoben, geteilt und entfernt wurden und wie viele Marken neu sind. Reconform ist ein einziger Undo-Schritt.

Voraussetzungen: Startzeitcode und Bildrate des Projekts passen zur EDL (Knopf **PROJEKT...**). Passen die Zeiten nicht, meldet die App „Die Zeiten der EDL passen nicht zum Startzeitcode des Projekts - bitte im Projektfenster prüfen“. Liegen Takes mit gesperrter Position im Weg, bricht Reconform mit einer Meldung ab. Während einer Aufnahme oder beim Speichern ist Reconform nicht möglich.{{ Eine AAF-Datei als Eingang wird noch nicht unterstützt.}{}}

### 6.14 Beep setzen und Stimme verfremden

Einzelne Wörter oder ganze Abschnitte lassen sich durch einen Piepton ersetzen oder mit verfremdeter Stimme wiedergeben. Die App schneidet die Stelle aus und setzt eine neue Region an ihren Platz. Länge und Zeitlage bleiben gleich. {{Cmd+Z macht den Schritt rückgängig.}{Widerrufen macht den Schritt rückgängig.}}

1.  Wählen Sie die Stelle: Wörter im Skript-Editor, einen Zeitbereich oder einen oder mehrere Takes in der Zeitleiste.
2.  Wählen Sie per Rechtsklick **Beep** oder **Stimme verfremden**. Für die Auswahl in der Zeitleiste stehen dieselben Befehle im Menü **Bearbeiten**.

**Stimme verfremden** bietet sechs Klangfarben: **Tiefer**, **Höher**, **Stark**, **Zwei Stimmen**, **Roboter** und **Flüstern**.

**Wörter durch Beep ersetzen ...** sucht Wörter im Transkript. Geben Sie eines oder mehrere ein, durch Kommas getrennt. Die Liste zeigt alle Fundstellen mit Zeit und Umgebung, ein Klick auf eine Zeile springt dorthin. Ganze Wörter sind angehakt, Wortteile nicht. Erst der Knopf unten rechts ersetzt die angehakten Stellen. Der Befehl braucht ein Transkript ([Abschnitt 5.2](#k5-2)).

Im Transkript steht an der ersetzten Stelle `[Beep]`, auch in exportierten Untertiteln und Texten.{{ In AAF und AES31 ist die ersetzte Stelle in der mitgelieferten Tondatei still.}{}}

Beachten Sie zwei Punkte, wenn eine Stelle geheim bleiben soll:

- Die Originalaufnahme bleibt im Projektordner. Geben Sie dann nicht das Projekt weiter, sondern den Export.
- Eine verfremdete Stimme ist schwerer zu erkennen, aber nicht anonym. Sprechweise, Dialekt und Wortwahl bleiben.

### 6.15 Schnitt vorhören und Regionen gruppieren

**Schnitt vorhören:** Wählen Sie den Bereich aus, den Sie herausschneiden möchten: einen Zeitbereich über die Spuren oder eine oder mehrere Regionen. {{Drücken Sie **Alt+Leertaste** oder wählen Sie Bearbeiten \> **Schnitt vorhören**.}{Wählen Sie Bearbeiten \> **Schnitt vorhören** (Tastatur: Alt+Leertaste).}} Die Wiedergabe beginnt um den PRE-Wert vor dem Bereich ([Abschnitt 4.2](#k4-2)), springt über den Bereich und spielt danach weiter, bis Sie stoppen. Alle Spuren springen mit. So hören Sie, wie der Schnitt klingt, bevor Sie ihn ausführen. Am Projekt ändert sich nichts. Läuft die Wiedergabe schon, beginnt sie neu vor dem Bereich.

**Regionen gruppieren:** Wählen Sie mindestens zwei Regionen aus, {{auch auf verschiedenen Spuren (Cmd+Klick), und drücken Sie **Cmd+G** oder wählen Sie Bearbeiten \> **Regionen gruppieren**.}{auch auf verschiedenen Spuren (mit angeschlossener Tastatur: Cmd halten und antippen), und wählen Sie Bearbeiten \> **Regionen gruppieren** (Tastatur: Cmd+G).}} Vor dem Namen jeder Region der Gruppe erscheinen zwei Kettenglieder. Ein Klick auf eine Region der Gruppe wählt die ganze Gruppe aus. Auf alle Regionen der Gruppe wirken dann:

- Verschieben, Schieben, Kopieren, Einfügen, Duplizieren (Cmd+D), Löschen und Platzieren per Spot
- Kürzen und Verlängern an der Kante, Blenden: alle Regionen ändern sich um denselben Betrag
- Dehnen: Schalten Sie das Dehnen an einer Region scharf und ziehen Sie ihre Kante, dehnt sich die ganze Gruppe im selben Verhältnis. Die gegenüberliegende Kante der Gruppe bleibt stehen.
- Teilen (Cmd+E): alle Regionen unter dem Abspielkopf werden geteilt. Was rechts vom Schnitt liegt, bildet eine eigene Gruppe.
- Position sperren und Stummschalten (M)

Eine eingefügte oder duplizierte Kopie einer Gruppe ist wieder eine Gruppe. {{**Cmd+Shift+G** oder Bearbeiten \> **Gruppe auflösen**}{Bearbeiten \> **Gruppe auflösen** (Tastatur: Cmd+Shift+G)}} löst die Gruppe der Auswahl wieder auf. Gruppieren und Auflösen lassen sich rückgängig machen und werden mit dem Projekt gespeichert.

## 7 Assist-Modus und AUTO MIX

Im Assist-Modus übernimmt die App die Mischung. {{**AUTO MIX** (oder Cmd+M) bearbeitet}{**AUTO MIX** bearbeitet}} die Stimme, senkt Musik und Atmo unter der Sprache ab und bringt die Mischung auf die Lautheit des gewählten Profils. Nach dem Start ist der Assist-Modus aktiv.

### 7.1 Vorbereitung: Profil, Mischart und Rollen

Unter **PROJEKT...** \> Lautheitsprofil legen Sie fest, für welche Norm Sie liefern. Das Profil bestimmt nur die Lieferung: die Ziel-Lautheit, die höchste zulässige Spitze (True Peak) und die Normalisierung. Wie die Mischung klingt, bestimmt die Mischart (siehe unten).

| Gruppe    | Profil                  | Lautheit           | True Peak         |
|-----------|-------------------------|--------------------|-------------------|
| TV/Radio  | EBU/ARD-ZDF             | -23 LUFS           | -1 dBTP           |
| TV/Radio  | ATSC A/85 (USA)         | -24 LUFS           | -2 dBTP           |
| TV/Radio  | ARIB TR-B32 (Japan)     | -24 LUFS           | -1 dBTP           |
| TV/Radio  | OP-59 (Australien)      | -24 LUFS           | -2 dBTP           |
| TV/Radio  | CST-RT-040 (Frankreich) | -23 LUFS           | -3 dBTP           |
| Streaming | Podcast                 | -16 LUFS           | -1 dBTP           |
| Streaming | YouTube                 | -14 LUFS           | -1 dBTP           |
| Weitere   | Hörbuch                 | -18 LUFS           | -3 dBTP           |
| Weitere   | Studio 0 dB             | kein Lautheitsziel | Spitze auf 0 dBTP |

**Mischart:** Sie legt fest, wie der AUTO MIX die Spuren gewichtet, unabhängig vom Lautheitsprofil. Sie wählen sie mit der Taste neben **AUTO MIX** in der Transportleiste oder unter **PROJEKT...** in der Zeile **Mischart**. Ein Wechsel lässt sich rückgängig machen.

| Mischart          | Leistentaste |
|-------------------|--------------|
| Beitrag / Magazin | BEITRAG      |
| Trailer / Promo   | TRAILER      |
| Doku              | DOKU         |
| Sport / Kommentar | SPORT        |
| Podcast / Talk    | PODCAST      |
| Hörbuch / Hörspiel| HÖRBUCH      |

Die Grundeinstellung ist **Beitrag / Magazin**. Die Mischart setzt die Startwerte, etwa wie weit das Bett unter der Stimme liegt. Bei **Trailer / Promo** führen Musik und Effekte, und der Sprecher sitzt dichter darüber. Steht die Mischart noch auf der Grundeinstellung, stellt das Lautheitsprofil Podcast sie auf **Podcast / Talk** um, und die App meldet das. Wechseln Sie danach zu einem anderen Profil, geht die Mischart zurück, sofern Sie sie nicht selbst gewählt haben.

Bei **Beitrag / Magazin**, **Podcast / Talk** und **Trailer / Promo** senkt der AUTO MIX Musik und Atmo unter Sprecher und O-Ton auf zwei Wegen ab. Eine Volume-Kurve nimmt die Lautstärke zurück, und dynamische EQ-Bänder senken zusätzlich den Bereich der Stimme ab. Der Bass geht dadurch weniger zurück als die Mitten. Die Bänder hören auf den AUX-Bus „Sprecher-Key“, den der AUTO MIX dafür anlegt ([Abschnitt 8.6](#k8-6)). Bei den anderen Mischarten arbeitet nur die Volume-Kurve.

**Eigene Mischart:** Passt eine Mischart im Grunde, korrigieren Sie aber nach jedem AUTO MIX dieselben Fader, speichern Sie diese Korrektur als eigene Mischart. Sie hält nur die Pegelverhältnisse zwischen den Rollen fest, nicht den Klang: EQ, Kompressor und die übrige Bearbeitung kommen weiter aus den Rollen und aus der Mischart, auf der sie aufbaut.

1. Wählen Sie die Mischart, die Ihnen am nächsten kommt, und klicken Sie **AUTO MIX**.
2. Ziehen Sie die Fader, bis die Balance stimmt, zum Beispiel Sprecher und O-Ton +2,5 dB, Effekte -2 dB.
3. Klicken Sie die Taste der Mischart und wählen Sie **Als eigene Mischart speichern...**. Das Fenster zeigt je Rolle den Mittelwert ihrer Fader; Sie können die Werte dort noch ändern. Geben Sie einen Namen ein und klicken Sie **Speichern**.

Im Assist-Modus gehen die Fader danach um diesen Wert zurück, meist auf 0: Der Anteil steckt jetzt in der Mischart, und der AUTO MIX rechnet ihn ein. Im Manual-Modus bleiben die Fader stehen; die eigene Mischart wirkt beim nächsten AUTO MIX im Assist-Modus.

Eigene Mischarten stehen unter **Eigene Mischarten** in der Liste der Taste neben **AUTO MIX** und unter **PROJEKT...** in der Zeile **Mischart**. Die Taste zeigt dann ihren Namen. Das Projekt speichert eine Kopie der Werte und klingt deshalb auch {{auf einem anderen Rechner gleich}{auf einem anderen Gerät gleich}}.{{ **Eigene Mischarten im Finder zeigen** öffnet den Ordner mit den Dateien; von dort können Sie sie an einen anderen Rechner weitergeben oder löschen.}{ **Eigene Mischart löschen** im selben Menü entfernt eine Mischart wieder.}} Speichern Sie unter einem vorhandenen Namen, fragt die App, ob sie ihn ersetzen soll.

Projekte, die mit den früheren Profilen Trailer, Doku, Sport, Podcast oder Hörbuch gespeichert wurden, öffnen mit dem passenden Lautheitsprofil und der passenden Mischart.

Jede Spur braucht außerdem eine Rolle. Sie teilt der Automatik mit, was auf der Spur liegt. Die Rolle wählen Sie über die Rollentaste im Spurkopf oder im Mixer.

| Rolle                    | Kürzel | Pegel im Verhältnis zum Sprecher | Bearbeitung durch die Automatik                                                    |
|--------------------------|--------|----------------------------------|------------------------------------------------------------------------------------|
| Sprecher                 | SPR    | Bezugspegel                      | Stimme wird bearbeitet und im Pegel ausgeglichen                                   |
| O-Ton                    | OT     | gleich laut (0 LU)               | Wird gegen den Sprecher ausgeglichen, eigene Stimmkette                            |
| Musik                    | MUS    | 4 LU leiser                      | Wird unter Sprecher und O-Ton abgesenkt                                            |
| Effekte                  | FX     | 4 LU leiser                      | Wird abgesenkt                                                                     |
| Atmo                     | ATMO   | 14 LU leiser                     | Wird abgesenkt                                                                     |
| Stadion                  | STAD   | 5 LU leiser                      | Pegelsprünge werden ausgeglichen, die Spur wird aber nie abgesenkt                 |
| IT-Vormischung           | IT     | etwa 2 LU leiser                 | Für eine fertige Vormischung aus dem Schnitt, verhält sich wie „Keine Rolle“ |
| Keine Rolle              | ROLLE  | etwa 2 LU leiser                 | Wird unter Sprecher und O-Ton abgesenkt, ohne Klangbearbeitung                      |

Neue Spuren haben die Rolle Sprecher. Eine Mono-Zuspielspur wird über den Menüpunkt „Sprecher - zur Sprecherspur machen“ zur Sprecherspur. Ohne Sprecherspur führt der O-Ton: Musik und Atmo werden dann unter ihm abgesenkt. Wo keine Musik spielt, liegt die Atmo etwas höher.

### 7.2 AUTO MIX starten

1.  Es muss mindestens eine Aufnahme vorhanden sein, und Solo darf nicht aktiv sein.
{{2.  Drücken Sie **AUTO MIX** rechts in der Transportleiste oder Cmd+M.}{2.  Tippen Sie auf **AUTO MIX** rechts in der Transportleiste. Ohne Abo öffnet sich die Seite **Abo** ([Abschnitt 1.4](#k1-4)).}}
3.  Ein Fortschrittsfenster zeigt die einzelnen Schritte: vorbereiten, Stimme aufbereiten, Kompression und Pegel, Klang, Bett und Ducking, Lautheit. Mit **Abbrechen** beenden Sie den Vorgang jederzeit.
4.  Danach spielen Sie mit **PLAY** die fertige Mischung ab.

Vor der Berechnung stellt die App im Assist-Modus die Fader aller Spuren, Gruppen und VCAs auf 0 dB. Das lässt sich rückgängig machen. Wurden auf Zuspielspuren bereits eigene Automationspunkte gesetzt, fragt die App: **Neu berechnen**, **Eigene behalten** oder **Abbrechen**.

**AUTO MIX** startet nicht während einer Aufnahme („Nicht während der Aufnahme.“), bei aktivem Solo („**SOLO** ausschalten, bevor der AUTO MIX läuft.“) und im Manual-Modus. Im Manual-Modus normalisiert stattdessen der Export.

### 7.3 Ergebnis des AUTO MIX

Alle Entscheidungen der Automatik lassen sich ansehen und ändern:

- **Clip-Gain-Linie der Stimme:** Die Lautstärke der Sprache wird über eine Linie am Take ausgeglichen, im Bereich von bis zu 9 dB nach oben oder unten. Ihre eigene Korrektur liegt als zweite Ebene darüber.
- **Ducking als Volume-Automation:** Das Absenken von Musik und Atmo unter der Sprache steht als Kurve in der Lautstärke-Automation der jeweiligen Spur.
- **Werte im Kanalzug:** EQ, Kompressor, De-Esser und die anderen Module sind mit den berechneten Werten belegt. Rechtsklick auf eine Taste \> **Ansehen...** zeigt das Modul gesperrt mit diesen Werten.

Musik, Effekte, Atmo und O-Ton haben je einen eigenen Spitzenschutz. Er greift nur, wenn die fertige Datei sonst über die True-Peak-Grenze des Profils käme. Ein lauter Einschlag in der Musik drückt deshalb nicht mehr das ganze Bett.

Leuchtet **AUTO MIX** blau, passt die gespeicherte Mischung nicht mehr zum Projekt, etwa nach einer neuen Aufnahme oder einem Schnitt. Drücken Sie den Knopf dann erneut.

Nach einem Update der App kann **AUTO MIX** auch bei einem unveränderten Projekt blau leuchten, weil sich die Berechnung geändert hat. Drücken Sie den Knopf dann erneut.

### 7.4 Einstellmöglichkeiten im Assist-Modus

- Die Fader der Spuren lassen sich bewegen. Die Fader der Gruppe VOICE und des Masters sind im Assist-Modus fest eingestellt (Anzeige **FIXED**).
- Die Tasten im Kanalzug schalten Module nur ein und aus. Die Einstellung der Module übernimmt die Automatik.
{{- Insert-Slots für Plugins sind sichtbar, aber erst im Manual-Modus aktiv.
}{}}- Ausgänge, Sends, Gruppen und AUX-Busse können Sie ansehen, aber nur im Manual-Modus ändern.

Wer selbst mischen möchte, wechselt mit **MANUAL** in den Manual-Modus. Die Mischung des AUTO MIX wird dabei vollständig als Ausgangspunkt übernommen ([Kapitel 8](#k8)).

## 8 Manual-Modus: Mixer, Kanalzug, Gruppen, Master

Im Manual-Modus ist voyzSESSION PRO eine vollwertige DAW, und Sie mischen selbst. Die App verändert keine Fader, die Abhöre spielt ohne zusätzliche Bearbeitung, und der Export schreibt genau das in die Datei, was Sie hören.

### 8.1 In den Manual-Modus wechseln

Klicken Sie in der Transportleiste auf **MANUAL**. Der Wechsel funktioniert auch während der Wiedergabe und wird ohne Knacken überblendet.

Üblicher Ablauf: Im Assist-Modus aufnehmen und **AUTO MIX** ausführen, danach in den Manual-Modus wechseln. Kanalzug, Module, Pegellinien und Ducking werden so übernommen, wie sie zuletzt geklungen haben. Anschließend korrigieren Sie die Stellen, die Sie anders haben möchten.

| Funktion                      | Assist                     | Manual                                          |
|-------------------------------|----------------------------|-------------------------------------------------|
| Knopf AUTO MIX                | sichtbar                   | ausgeblendet                                    |
| Tasten im Kanalzug            | nur ein/aus                | ein/aus, öffnet das Modul zur Bearbeitung       |
{{| Insert-Slots (Plugins)        | sichtbar, inaktiv          | aktiv                                           |
}{}}| Automation                    | aus (Anzeige AUTO in Grau) | Read, Touch, Latch, Write, Trim                 |
| Fader VOICE und Master        | fest (Anzeige FIXED)       | frei                                            |
| Ausgänge, Sends, Gruppen, AUX | ansehen                    | bearbeiten                                      |
{{| Polarität (Ø) und BYP         |}{| Polarität (Ø)                 |}} sichtbar, nicht bedienbar  | bedienbar                                       |
| Saturate und Hall             | nicht hörbar               | hörbar                                          |
| Normalisierung                | immer, durch den AUTO MIX  | nur mit Haken „Normalisieren“ im Export-Fenster |

Übersteuert die Mischung im Manual-Modus, schützt ein Begrenzer am Ausgang das Gehör. Die App meldet dann, dass der Export übersteuern würde. Ziehen Sie in diesem Fall den Master-Fader herunter oder setzen Sie beim Export den Haken „Normalisieren“.

### 8.2 Mixer

{{Den Mixer öffnen Sie mit **MIXER** in der Kopfleiste. Von links}{Den Mixer öffnen Sie mit **MIXER** in der Kopfleiste. Er gehört zum Abo ([Abschnitt 1.4](#k1-4)). Von links}} nach rechts stehen die Spuren, die Gruppen (zuerst VOICE und IT, dann Ihre eigenen), die AUX-Busse und die VCAs. Dieser Bereich lässt sich seitlich verschieben. {{Rechts stehen fest der Master und der Kanalzug CUE.}{Rechts steht fest der Master.

Über den Kanalzügen liegen Schalter für ihre Bereiche: **DSP**, **SENDS**, **EIN-/AUSGANG**, **AUTOMATION**, **PAN** und **LINK / VCA**. Ab Werk sind Ein-/Ausgang und Link / VCA ausgeblendet. Je weniger Bereiche Sie zeigen, desto größer werden die Kanalzüge.}}

Jede Spur hat einen Kanalzug mit folgenden Bereichen, von oben nach unten:

1.  **DSP-Tasten:** die neun eingebauten Klangmodule ([Kapitel 9](#k9))
2.  **EINGANG:** Eingang des Interfaces. Rechts in der Überschrift liegt die Taste **Ø** für die Polarität.
{{3.  **INSERTS:** fünf Plätze für Plugins ([Kapitel 10](#k10)). Rechts in der Überschrift liegt die Taste **BYP**.
4.  **SENDS:** fünf Plätze für Sends auf AUX-Busse ([Abschnitt 8.5](#k8-5))
5.  **AUSGANG:**}{3.  **SENDS:** drei Plätze für Sends auf AUX-Busse ([Abschnitt 8.5](#k8-5))
4.  **AUSGANG:**}} Ziel der Spur, per Klick wählbar ([Abschnitt 8.4](#k8-4))
6.  Automationsmodus ([Kapitel 11](#k11))
7.  **PAN:** Position im Stereobild, bei Stereospuren **BAL**
8.  **LINK** und **VCA** ([Abschnitt 8.7](#k8-7))
9.  Fader mit Pegelanzeige, Bereich minus unendlich bis +12 dB. Der Fader nutzt die ganze freie Höhe des Fensters.
10. **S**, **M**, Aufnahmetaste und **I:** Solo, Stummschaltung, Aufnahmebereitschaft, Eingang abhören
11. Rolle und Name

Der Fader wirkt in beiden Modi {{hinter den Klangmodulen und Plugins der Spur.}{hinter den Klangmodulen der Spur.}}

- **Ø** dreht die Polarität der Spur. Sie ist die erste Stufe des Kanalzugs, noch vor der Rauschunterdrückung. Umschalten lässt sie sich nur im Manual-Modus.
{{- **BYP** umgeht alle Plugins des Kanalzugs auf einmal. Ein weiterer Klick schaltet sie wieder ein. Die Taste ist nur im Manual-Modus bedienbar und nur, wenn ein Plugin geladen ist.
}{}}- **I** entspricht der Taste I im Spurkopf ([Abschnitt 4.1](#k4-1)).{{ Alt+Klick wirkt auf alle Spuren.
- **Solo Safe:** Cmd+Klick auf **S**.}{
- **Solo Safe** (mit angeschlossener Tastatur): Cmd halten und **S** antippen.}} Andere Solos schalten diese Spur dann nicht stumm. Die Taste zeigt (S).
{{- **Record Safe:** Cmd+Klick auf die Aufnahmetaste. Die Spur lässt sich dann nicht scharf schalten, auch nicht per Alt+Klick, über den Spurkopf oder am Bedienpult.}{- **Record Safe** (mit angeschlossener Tastatur): Cmd halten und die Aufnahmetaste antippen. Die Spur lässt sich dann nicht scharf schalten, auch nicht über den Spurkopf.}} Die Taste zeigt ihr Symbol in Klammern.
- **Rolle:** Ein Klick auf die Rolle unten im Kanalzug ändert sie, wie im Spurkopf.

Polarität, Solo Safe und Record Safe lassen sich rückgängig machen und werden mit dem Projekt gespeichert.

Per Rechtsklick auf einen Kanalzug oder auf eine freie Stelle des Mixers erreichen Sie:

- **Kanalzug-Ansicht:** blendet Bereiche in allen Kanalzügen ein oder aus. {{Zur Wahl stehen DSP-Tasten, Inserts, Sends,}{Zur Wahl stehen DSP-Tasten, Sends,}} Ein-/Ausgang, Automationsmodus, Pan sowie Link / VCA.
- **Zugarten zeigen:** blendet Spuren, Gruppen, {{AUX, VCA sowie Master und Cue einzeln}{AUX, VCA und Master einzeln}} ein oder aus. **Alle zeigen** blendet alles wieder ein. Ausgeblendete Kanalzüge wirken weiter.
- **VCA-Mitglieder folgen dem VCA** ([Abschnitt 8.7](#k8-7))

Diese Einstellungen merkt sich die App für alle Projekte. Im Kontextmenü eines Kanalzugs legen Sie auch zwei Monospuren zu einer Stereospur zusammen oder trennen sie wieder.

Neben dem Fader zeigt ein cyanfarbener Balken die Pegelreduktion (Gain Reduction) des Kompressors, mit Markierungen bei 6 und 12 dB.

### 8.3 DSP-Tasten

Jeder Kanalzug hat ein Raster aus neun Tasten. In Leserichtung entspricht es der Reihenfolge im Signalweg:

|                |                |                |
|----------------|----------------|----------------|
| REPR Restauration | NR Rauschunterdrückung | EQ Equalizer   |
| TAME Resonanz  | DES De-Esser   | CMP Kompressor |
| BRTH De-Breath | SAT Saturate   | REV Hall       |

- Einschalten öffnet das Modul, Ausschalten schließt es. Ist ein Modul bereits eingeschaltet, öffnet der erste Klick nur das Fenster.
- **Reihenfolge ändern:** EQ, TAME, DES, CMP, BRTH und SAT {{lassen sich wie Inserts an einen anderen Platz ziehen.}{lassen sich an einen anderen Platz ziehen.}} Ein blaues Sternchen zeigt an, dass die Reihenfolge geändert wurde. Rechtsklick \> Standardreihenfolge stellt sie wieder her. REPR und NR stehen fest am Anfang, REV fest am Ende. Diese Tasten tragen einen kleinen Punkt.
- Eine graue Taste mit dem Hinweis „Nur im Manual“ wirkt nur im Manual-Modus.

Zuspielspuren (Musik, Atmo, O-Ton usw.) haben dasselbe Raster. Alle neun Module lassen sich auf jeder Spur einschalten, auch mit den Rollen „Keine Rolle“ und „IT-Vormischung“. SAT und REV wirken auf jeder Spur nur im Manual-Modus. REPR enthält auf Zuspielspuren nur De-Click, kein De-Plosive.

Die Rolle bestimmt, welche Module im Assist-Modus in der Grundeinstellung eingeschaltet sind:

- Mit „Keine Rolle“ und „IT-Vormischung“ sind alle Module aus. Auch der AUTO MIX schaltet dort keines ein.
- **DES** ist nur auf Sprecher- und O-Ton-Spuren eingeschaltet, **BRTH** nur auf Sprecherspuren.
- Den **De-Esser** können Sie auf jeder Spur einschalten. Außerhalb von Sprache beginnt er mit ALLROUND, denn SINGLE VOCAL reagiert nur auf die Zischlaute einer Stimme ([Abschnitt 9.5](#k9-5)).
- **NR** ist auf jeder Spur aus.

**Rolle wechseln:** Bekommt eine Zuspielspur eine andere Rolle, übernehmen EQ, CMP und DES im Assist-Modus die Grundeinstellung der neuen Rolle. Eine Taste, die Sie selbst umgeschaltet haben, bleibt so. Wechseln Sie von einer anderen Rolle zu „Keine Rolle“ oder „IT-Vormischung“, gehen EQ, TAME, DES und CMP immer aus. Im Manual-Modus bleiben die Tasten beim Rollenwechsel, wie sie sind. Wird eine Zuspielspur zur Sprecherspur oder umgekehrt, beginnen die Module in beiden Modi mit der Grundeinstellung; {{NR, REV, Inserts und Sends bleiben erhalten.}{NR, REV und Sends bleiben erhalten.}}

### 8.4 Gruppen und Ausgänge

Jede Spur, jede Gruppe und jeder AUX-Bus hat einen Ausgang. Eine Gruppe sammelt die Spuren, deren Ausgang auf sie zeigt. Ein AUX-Bus wird über Sends gespeist ([Abschnitt 8.5](#k8-5)). Gruppen und AUX-Busse haben denselben Kanalzug: Fader, Automationsmodus, {{**S** und **M**, fünf Insert-Plätze, Sends, Ausgang,}{**S** und **M**, Sends, Ausgang,}} das Feld **VCA** und ein Raster mit **EQ**, **TAME**, **CMP** und **REV**, das nur im Manual-Modus aktiv ist.

**VOICE und IT:** Ein neues Projekt hat zwei Gruppen. In VOICE laufen die Sprecherspuren, in IT alle anderen Spuren, also der Internationale Ton ohne Sprecher. Beide sind gewöhnliche Gruppen: Sie lassen sich umleiten und löschen wie jede andere. Im Assist-Modus ist der Fader von VOICE fest eingestellt (Anzeige **FIXED**).

**Ausgang einer Spur wählen:** Klicken Sie im Kanalzug auf das Feld unter **AUSGANG**, oder wählen Sie im Kontextmenü des Spurkopfs **Ausgang**. Zur Wahl stehen:

- **Master**
- jede Gruppe und jeder AUX-Bus
- **Neue Gruppe** und **Neuer AUX:** legt den Bus an und leitet die Spur dorthin
- **Kein Ausgang:** Die Spur geht nicht in die Mischung.

Ziele, die eine Rückkopplung ergeben würden, sind gesperrt und tragen den Zusatz „(würde eine Rückkopplung ergeben)“. Gehört die angeklickte Spur zu mehreren markierten Spuren, gilt die Wahl für alle markierten. So legen Sie mit **Neue Gruppe** mehrere Spuren in einem Schritt auf eine neue Gruppe. Ausgänge ändern Sie nur im Manual-Modus. Im Assist-Modus wechselt der erste Eintrag **Im Manual bearbeiten** in den Manual-Modus. Jede Änderung lässt sich rückgängig machen.

**Gruppe in Gruppe:** Auch Gruppen und AUX-Busse haben ein Feld unter **AUSGANG**. Darüber leiten Sie eine Gruppe in eine andere Gruppe oder einen AUX-Bus. Ein Bus mit **Kein Ausgang** klingt nicht mit.

**Rolle und Ausgang:** Eine neue Spur folgt der Gruppe ihrer Rolle. Ändern Sie die Rolle einer Spur, die in die Gruppe ihrer bisherigen Rolle lief, wechselt der Ausgang zur Gruppe der neuen Rolle. Ein anders gewählter Ausgang bleibt.

**S und M an Gruppen und AUX-Bussen:** **M** schaltet Ausgang und Sends des Busses stumm. **S** schaltet den Bus solo. Die Spuren und Busse, die in ihn laufen, bleiben hörbar.

**Umbenennen und löschen:** Ein Klick auf den Namen eines Gruppen- oder AUX-Kanalzugs öffnet ein Menü mit **Gruppe umbenennen ...** bzw. **AUX umbenennen ...** und **Gruppe löschen** bzw. **AUX löschen**. Löschen geht nur im Manual-Modus. VOICE und IT lassen sich genauso umbenennen und löschen. Wird der Bus noch benutzt, nennt eine Rückfrage die Ausgänge, Sends und Sidechains, die auf ihn zeigen. Nach dem Löschen stehen diese Ausgänge auf **Kein Ausgang**. Die betroffenen Spuren sind also stumm, bis Sie einen neuen Ausgang wählen. Sends und Sidechains auf den Bus werden entfernt. Widerrufen (Cmd+Z) holt alles zurück, auch eine gelöschte Gruppe VOICE oder IT. Neue Spuren einer Rolle, deren Gruppe fehlt, laufen auf den Master.

Ein Projekt kann bis zu 32 eigene Gruppen und AUX-Busse haben. VOICE und IT zählen dabei nicht mit.

### 8.5 AUX-Busse und Sends

Ein Send zweigt einen Teil des Signals einer Spur auf einen AUX-Bus ab, zusätzlich zum Ausgang. Ein typisches Beispiel ist ein gemeinsamer Hall: Mehrere Spuren schicken einen Anteil an einen AUX-Bus, {{auf dem der Hall sitzt, als **REV** oder als Plugin.}{auf dem der Hall **REV** eingeschaltet ist.}}

**Send anlegen:** Klicken Sie im Bereich **SENDS** auf einen leeren Platz. Das Menü zeigt die AUX-Busse und Ihre eigenen Gruppen sowie **Neuer AUX**. Ein neuer AUX-Bus heißt „AUX 1“, „AUX 2“ usw. und läuft auf den Master. Danach öffnet sich das Send-Fenster. Ein neuer Send beginnt bei -inf, damit sich am Klang nichts ändert, bis Sie ihn aufziehen.

**Bedienung am Platz:** Der Platz zeigt Ziel und Pegel. Ein vorangestelltes P steht für Pre-Fader. Ziehen nach oben oder unten ändert den Pegel. Unter -60 dB springt der Send auf -inf.{{ Alt+Klick setzt ihn auf 0 dB, ein Klick öffnet das Send-Fenster.}{ Antippen öffnet das Send-Fenster.}}

| Element            | Funktion                                                                        |
|--------------------|---------------------------------------------------------------------------------|
| Pegel              | -inf bis +12 dB, Doppelklick setzt 0 dB                                         |
| Pan                | Position im Stereobild des Ziels, nur wenn „Pan folgt der Spur“ aus ist         |
| Pre-Fader          | Abgriff vor dem Fader der Spur. In der Grundeinstellung aus (hinter dem Fader). |
| Pan folgt der Spur | Der Send übernimmt das Pan der Spur. In der Grundeinstellung an.                |
| Send stumm         | Schaltet den Send stumm                                                         |
| Ziel ...           | Anderen Bus wählen                                                              |
| Send entfernen     | Löscht den Send                                                                 |

Auch ein Pre-Fader-Send verstummt, wenn die Spur stummgeschaltet ist. Im Assist-Modus zeigt das Fenster die Werte gesperrt, mit dem Knopf **Im Manual bearbeiten**. Änderungen an Sends lassen sich rückgängig machen.

**Sends auf Bussen:** Gruppen und AUX-Busse {{haben ebenfalls fünf Send-Plätze.}{haben ebenfalls Send-Plätze.}} Ihr Ziel kann jede andere Gruppe und jeder andere AUX-Bus sein, auch VOICE und IT.

### 8.6 Sidechain

{{Über eine Sidechain reagiert ein Plugin oder ein EQ-Band auf}{Über eine Sidechain reagiert ein EQ-Band auf}} ein anderes Signal als das eigene. Ein Beispiel: Die Musik weicht nur zurück, wenn gesprochen wird. Quelle ist immer das Signal, das in einen AUX-Bus oder eine eigene Gruppe hineinläuft. Ein typischer Ablauf:

1.  Legen Sie auf der Sprecherspur einen Send mit **Neuer AUX** an und ziehen Sie ihn auf.
2.  Stellen Sie den Ausgang des neuen AUX-Busses auf **Kein Ausgang**. Dann klingt er nicht mit und dient nur als Quelle.
{{3.  Wählen Sie im Plugin oder im EQ-Band der Musikspur}{3.  Wählen Sie im EQ-Band der Musikspur}} diesen AUX-Bus als Sidechain.

{{**Plugins:** Im Fenster eines Plugins auf einer Spur steht oben die Zeile **Sidechain**. Dort wählen Sie **Keine Sidechain** oder einen Bus. Hat das Plugin keinen Sidechain-Eingang, ist die Auswahl gesperrt. Busse, die eine Rückkopplung ergeben würden, sind gesperrt und tragen den Zusatz „(würde eine Rückkopplung ergeben)“. Die Wahl lässt sich rückgängig machen.

}{}}**EQ-Bänder:** Bell- und Shelf-Bänder im EQ-Modul einer Spur haben die Taste **SC**. Sie wählt, worauf der Detektor des Bandes hört: **Eigenes Bandsignal** oder einen Bus. Die Sidechain wirkt zusammen mit **DYN** ([Abschnitt 9.3](#k9-3)). Im Menü **ANALYZER** blendet der Eintrag **SC** das Spektrum der Sidechain als gestrichelte Linie in der Farbe des Bandes ein, auf derselben Skala wie der Threshold. **SC** stellen Sie nur im Manual-Modus ein. Auf Gruppen, AUX-Bussen und Master gibt es die Taste nicht.

Wird ein Bus gelöscht, {{verlieren alle Plugins und EQ-Bänder, die auf ihn hören, ihre Sidechain. Bei EQ-Bändern schaltet sich dabei auch **DYN** aus.}{verlieren alle EQ-Bänder, die auf ihn hören, ihre Sidechain. Dabei schaltet sich auch **DYN** aus.}}

**Sprecher-Key des AUTO MIX:** Mit den Mischarten **Beitrag / Magazin**, **Podcast / Talk** und **Trailer / Promo** legt der AUTO MIX den AUX-Bus „Sprecher-Key“ ohne Ausgang an, wenn das Projekt Musik oder Atmo enthält. Alle Sprecher- und O-Ton-Spuren speisen ihn über einen Pre-Fader-Send mit 0 dB. Auf Musik- und Atmo-Spuren belegt der AUTO MIX im EQ-Modul vier dynamische Bell-Bänder bei 500 Hz, 1 kHz, 2 kHz und 4 kHz, die auf diesen Bus hören. Die Bänder ergänzen das Ducking in der Volume-Automation ([Abschnitt 7.1](#k7-1)). Effekt-Spuren bekommen keine solchen Bänder, ebenso wenig Spuren, deren Automation Sie mit **Eigene behalten** stehen lassen. Im Assist-Modus sehen Sie die Bänder per Rechtsklick auf **EQ** \> **Ansehen...**, im Manual-Modus können Sie sie ändern. Mit einer anderen Mischart entfernt der nächste AUTO MIX die Bänder. Der AUX-Bus bleibt bestehen, bis Sie ihn löschen.

### 8.7 VCA und Links

**VCA:** Ein VCA-Fader verändert die Lautstärke mehrerer Kanalzüge gemeinsam, führt aber selbst kein Audio. Sein Pegel und seine Automation kommen zum Fader jedes Mitglieds dazu. Mitglieder können Spuren, Gruppen und AUX-Busse sein.

- **Zuweisen:** Klicken Sie im Kanalzug auf das Feld **VCA** und wählen Sie **Kein VCA**, einen vorhandenen VCA oder **Neuer VCA**. Ein neuer VCA heißt „VCA 1“, „VCA 2“ usw. Ein Projekt hat bis zu acht VCAs.
- **VCA-Kanalzug:** Er steht hinter den AUX-Bussen und hat Fader, **S**, **M** und Automationsmodus. Über dem Fader steht die Zahl der Mitglieder. **S** und **M** wirken auf alle Mitglieder. Per Rechtsklick wählen Sie **VCA umbenennen...** oder **VCA löschen**. Nach dem Löschen klingen die Mitglieder ohne den Anteil des VCA.
- **VCA-Mitglieder folgen dem VCA:** Diesen Eintrag finden Sie im Kontextmenü des Mixers. In der Grundeinstellung ist er eingeschaltet. Der Fader eines Mitglieds zeigt dann die Summe aus eigenem Wert und VCA, und ein Zug daran ändert den eigenen Wert. Ist der Eintrag aus, bleibt der Fader auf dem eigenen Wert, und eine Marke zeigt die Summe. Am Ende des Faderwegs und bei einem VCA auf -inf gilt das auch bei eingeschaltetem Eintrag.
- **Zeitleiste:** In der Ansicht Volume eines Mitglieds zeigt eine blaue Linie mit der Aufschrift VCA, was am Ende wirkt: eigene Kurve, VCA-Wert und VCA-Kurve. Sie dient nur der Anzeige. Bearbeitet wird die eigene Kurve.
- Ist die Gruppe VOICE Mitglied eines VCA, ist dessen Fader im Assist-Modus fest eingestellt, wie der Fader von VOICE.

**Links:** Ein Link verbindet Spuren, sodass Lautstärke, Mute, Solo und Aufnahmebereitschaft gemeinsam reagieren. Klicken Sie im Kanalzug einer Spur auf das Feld **LINK** und wählen Sie **Kein Link**, einen vorhandenen Link oder **Neuer Link**. Ein neuer Link heißt „Link 1“, „Link 2“ usw. Ein Projekt hat bis zu 16 Links. Im Untermenü **Einstellungen von ...** finden Sie **Link aktiv**, **Lautstärke verknüpfen**, **Mute verknüpfen**, **Solo verknüpfen**, **Aufnahme verknüpfen**, **Link umbenennen...** und **Link löschen**.

- Die Fader bewegen sich relativ: Jedes Mitglied ändert sich um denselben dB-Wert.
{{- Halten Sie Control gedrückt, um den Link bei einer einzelnen Bedienung auszusetzen. **Alle Links}{- **Alle Links}} aussetzen (Kupplung)** schaltet alle Links vorübergehend ab. Die Kupplung wird nicht gespeichert.
{{- Links wirken im Mixer, im Spurkopf und am MCU-Pult.}{- Links wirken im Mixer und im Spurkopf.}} Eine Spur mit Record Safe wird auch über einen Link nicht scharf geschaltet.

### 8.8 Master

Der Master ist die Summe, die exportiert wird.

- Master-Fader mit Automation.
- **PRE-GAIN** (bis 24 dB nach oben oder unten) vor dem Fader. Hier legt der AUTO MIX seinen Pegelausgleich ab, damit der Fader nach dem Wechsel in den Manual-Modus auf 0 dB steht. Ziehen ändert den Wert, Shift erlaubt feine Schritte, Doppelklick setzt ihn auf 0.
- **EQ** und **CMP** (Bus-Kompressor), nur im Manual-Modus.
- **Pegelanzeigen:** Spitzenpegel links und rechts sowie Lautheit in LUFS als Momentan-, Kurzzeit- und integrierter Wert. Der große Wert LUFS I erscheint grün, wenn er höchstens 1 LU vom Ziel abweicht, orange bis 3 LU und rot darüber.
- **LRA**: der Lautheitsumfang, also wie stark die Lautheit über das Programm schwankt.
- **CLIP**-Anzeige: leuchtet nach einer Übersteuerung. Ein Klick auf den Kanalzug setzt sie zurück.
- **MONO** und **DIM** unten im Master-Kanalzug: **MONO** gibt die Mischung über die Lautsprecher in Mono wieder (L+R), **DIM** senkt die Lautsprecher um 20 dB ab. Beide wirken nur auf die Lautsprecher, nicht auf Export und Pegelanzeigen, und werden nicht gespeichert.

{{Der eigene Kanalzug **CUE** speist den Kopfhörerweg (**KOPFHÖRER**) und hat einen Insert-Platz.

}{}}## 9 Die Klangmodule

Jedes der neun Klangmodule hat ein eigenes Fenster. Alle Fenster sind gleich aufgebaut, damit Sie sich in jedem Modul sofort zurechtfinden. Die Anzeige beruht auf denselben Werten, mit denen auch Abhöre und Export rechnen.

**Aufbau der Fenster**

- **Kopfzeile:** links der Ein/Aus-Knopf, daneben der Name des Moduls und der Name der Spur. Dann folgt der Zustand mit einem farbigen Punkt. Rechts stehen je nach Modul das Preset-Menü, weitere Menüs und **Auf AUTO MIX zurücksetzen**.
- **Grafik:** zeigt, was das Modul tut. Die wirksame Kurve ist hell, Gemessenes (Spektrum, Pegelverlauf) erscheint als blau-violette Fläche, Pegelreduktion in Cyan. Bänder und Abschnitte haben eigene Farben. Rechts neben der Grafik stehen bei vielen Modulen Pegelanzeigen, zum Beispiel IN, OUT und GR.
- **Chipleiste** unter der Grafik: Betriebsarten, Abhörtasten und bei einigen Modulen eine Taste mit einer dB-Angabe, die den Anzeigebereich der Grafik einstellt. Eine Infozeile nennt die Latenz und die festen Eigenschaften des Moduls.
- **Reglerleiste:** die Regler in Gruppen mit Überschrift, zum Beispiel LEVEL, TIME und OUTPUT.

Die Beschriftungen der Regler, Schalter, Reiter und Gruppen sind in jeder Sprache englisch. Zustand, Legenden, Hinweise und Menüs erscheinen in der Sprache der App.

**Zustand in der Kopfzeile**

- „Werte aus dem AUTO MIX“ (blauer Punkt)
- „Bearbeitet (weicht vom AUTO MIX ab)“ (oranger Punkt)
- „Noch kein AUTO MIX - zeigt die Abhöre“
- „Noch nicht analysiert - Take aufnehmen oder AUTO MIX rechnen“
- „Assist: nur Anzeige - bearbeiten im Manual“

**Auf AUTO MIX zurücksetzen** stellt die Werte der Automatik wieder her. Diesen Knopf haben EQ, COMP, DE-ESS, TAME und SATURATE.

**Bedienung**

- Regler verstellen Sie durch senkrechtes Ziehen. In EQ, COMP, DE-ESS, TAME und SATURATE öffnet ein Klick ohne Ziehen ein Feld, in das Sie den Wert eintippen.
- Die Fenster bleiben vor dem Hauptfenster, auch während der Wiedergabe. Ihre Größe lässt sich ändern, nur das Hall-Fenster hat eine feste Größe.
{{- Cmd+Z, Cmd+Shift+Z, Cmd+S und die Leertaste}{- Mit angeschlossener Tastatur: Cmd+Z, Cmd+Shift+Z, Cmd+S und die Leertaste}} funktionieren auch, wenn ein Modulfenster im Vordergrund ist.

**Im Assist-Modus** öffnet Rechtsklick auf die Taste im Kanalzug \> **Ansehen...** das Modul gesperrt. Die Regler sind abgedunkelt und zeigen die Werte, mit denen die Abhöre rechnet. Unter dem Modul steht „Vom **AUTO MIX** eingestellt“ und „Assist: nur ansehen“. Der Knopf **Im Manual bearbeiten** wechselt in den Manual-Modus und gibt das Modul frei. Für EQ und COMP auf Gruppen und Master lautet der Hinweis „Gruppen und Master: wirkt nur im Manual“.

**Presets** (EQ, DE-ESS, TAME, SATURATE, REPAIR und REVERB): Der Knopf zeigt den Namen des Presets, dem die Einstellung entspricht. Nach einer Änderung steht ein Sternchen dahinter. Das Menü enthält die Werks-Presets nach Kategorien, {{außerdem „Eigene“, „Preset speichern...“ und „Preset-Ordner zeigen“. Eigene Presets liegen unter `~/Library/Application Support/voyzSESSION/Presets/`.}{außerdem „Eigene“ und „Preset speichern...“. Ein eigenes Preset entfernen Sie dort mit „Preset löschen“.}} Im Assist-Modus lassen sich Presets nicht laden. Der Kompressor hat ein eigenes Preset-Menü (siehe [9.6](#k9-6)), NR und DE-BREATH haben keine Presets.

### 9.1 REPR: Restauration (De-Click und De-Plosive)

De-Click entfernt Klicks und Schmatzgeräusche im Mund, De-Plosive senkt Popplaute bei P und B unter 240 Hz ab. Das Fenster heißt REPAIR.

[[IMG:repr.png|Das Modul REPAIR mit De-Click und De-Plosive]]

Die Grafik zeigt oben die ganze Spur und darunter eine Lupe um den Abspielkopf. Gefundene Klicks erscheinen als Punkte über der Wellenform. Die Legende unterscheidet „Aufnahme“ und „Von De-Click entfernt“ (Cyan). Die Infozeile nennt die Latenz (0 ms) und die Zahl der reparierten Klicks, auch je Minute.

Die Reglerleiste hat zwei Gruppen, jede mit einem eigenen Ein/Aus-Knopf in der Überschrift: **DE-CLICK** und **DE-PLOSIVE**.

| Regler         | Bereich     | Grundeinstellung | Funktion                                                               |
|----------------|-------------|------------------|------------------------------------------------------------------------|
| SENSITIVITY    | 0 bis 10    | 4                | Wie viele Klicks erkannt werden, mehr bedeutet auch leisere Klicks     |
| FREQUENCY SKEW | -10 bis +10 | 0                | Verschiebt Erkennung und Reparatur zu tieferen oder höheren Frequenzen |
| CLICK WIDENING | 0 bis 10 ms | 4 ms             | Verlängert die Reparatur um jeden Klick, für Klicks mit Ausklang       |

Ein Doppelklick setzt einen Regler auf die Grundeinstellung zurück{{, mit gedrückter Shift-Taste ziehen Sie fein.}{.}} **CLICKS ONLY** spielt nur ab, was De-Click entfernt. Das wirkt nur beim Abspielen und nie im Export. De-Plosive arbeitet live und ohne Latenz mit festen Einstellungen. Es wirkt nur auf Sprecherspuren.

REPAIR hat keine Werks-Presets, eigene Presets lassen sich speichern. Im Assist-Modus arbeitet De-Click auf Sprecherspuren nicht. Der Zustand lautet dort „Assist: feste Einstellung, schalten mit REPR“. Im Manual-Modus schalten Sie De-Click und De-Plosive im Modul.

### 9.2 NR: Rauschunterdrückung

NR entfernt gleichmäßige Hintergrundgeräusche wie Lüfter, Brummen oder Raumrauschen. Ein neuronales Netz trennt dabei Stimme und Geräusch.

[[IMG:nr-2.png|Das Modul NR mit dem Regler AMOUNT]]

Der Ein/Aus-Knopf steht wie bei allen Modulen links in der Kopfzeile. Der Zustand lautet „Läuft live in Abhöre und Export“, „NR ist aus - oben links einschalten“, „Kein NR beim Mithören des Eingangs (Spur scharf)“ oder „Startet mit der Wiedergabe“.

Die Grafik zeigt während der Wiedergabe das Spektrum: den Eingang als Linie, den Ausgang als Fläche und das Entfernte in Cyan. Ohne Wiedergabe steht dort „Wiedergabe starten, um den Pegel zu sehen“.

Die Gruppe **REDUCTION** hat einen einzigen Regler, **AMOUNT** (0 bis 100, Grundeinstellung 100). Ein Doppelklick setzt ihn auf 100{{, mit gedrückter Shift-Taste ziehen Sie fein.}{.}} Die Änderung wirkt sofort in der Abhöre.

NR steht auf allen Spuren zur Verfügung, auf Sprecherspuren und auf allen Zuspielspuren. Es ist in der Grundeinstellung ausgeschaltet, und auch der AUTO MIX schaltet es nicht ein. Im Assist-Modus schaltet die Taste NR nur ein und aus, im Manual-Modus öffnet sie das Modul.

### 9.3 EQ: Equalizer

Der EQ verändert den Klang einer Spur, zum Beispiel um eine Stimme heller oder wärmer zu machen oder um dröhnende Frequenzen abzusenken.

[[IMG:eq.png|Das EQ-Modul mit Analyzer, Bändern und Dynamik-Reglern]]

In der Kopfzeile stehen außer den üblichen Elementen das Preset-Menü und der Knopf **ANALYZER**. Unter der Grafik stehen neun Bandknöpfe mit Frequenz und Verstärkung: Low cut (Hochpass, 20 Hz bis 1 kHz, 12 dB/oct), Bell 1 bis Bell 5, High shelf, High cut (Tiefpass, 1 bis 20 kHz, 12 dB/oct, in der Grundeinstellung aus) und Air (Regal, 8 kHz, in der Grundeinstellung aus). Ein „D“ am Bandknopf zeigt ein dynamisches Band, ein „S“ ein vorgehörtes Band. Bandpunkte lassen sich in der Grafik ziehen.{{ Das Mausrad über einem Punkt ändert die Güte.}{}} Die Grafik zeichnet jede Bandkurve dünn und die Gesamtkurve hell. Rechts zeigen IN und OUT den Pegel vor und nach dem EQ.

Die Reglerleiste gilt für das gewählte Band. Gruppe **BAND**:

| Regler    | Bereich                                                   |
|-----------|-----------------------------------------------------------|
| FREQ (Hz) | Frequenz in Hz                                            |
| GAIN (dB) | -18 bis +18 dB                                            |
| Q         | Bell 0,15 bis 14, Shelf 0,1 bis 10, Low Cut und High Cut 0,3 bis 4 |

Dazu kommen der Ein/Aus-Knopf des Bandes und **SOLO**. {{SOLO (oder Alt+Klick auf einen Bandpunkt, solange gehalten) spielt}{SOLO spielt}} nur den Frequenzbereich dieses Bandes ab. Das funktioniert auch im Assist-Modus und wirkt sich nie auf den Export aus.

Gruppe **DYNAMICS**: Bell- und Shelf-Bänder lassen sich mit **DYN** dynamisch schalten. Das Band reagiert dann auf den Pegel und senkt eine Frequenz zum Beispiel nur ab, wenn sie zu laut wird. Regler: **RANGE** (-24 bis +24 dB), **THRESHOLD** (-80 bis 0 dB), **ATTACK** (0,1 bis 500 ms), **RELEASE** (5 ms bis 5 s). Mit **AUTO** passt sich die Rücklaufzeit dem Material an, der Regler RELEASE ruht dann.

**Sidechain:** Mit **SC** hört das dynamische Band auf einen AUX-Bus statt auf das eigene Signal. Das Menü bietet „Eigenes Bandsignal“ und die vorhandenen AUX-Busse. Ein Bus, der eine Rückkopplung ergeben würde, ist gesperrt und trägt den Zusatz „(würde eine Rückkopplung ergeben)“. Ohne AUX-Bus steht dort „Kein AUX-Bus“. SC wirkt zusammen mit DYN. Die Zeile neben den Reglern lautet dann zum Beispiel „Detektor hört ... (Sidechain)“. Im Analyzer erscheint der Pegel der Sidechain als gestrichelte Linie in der Farbe des Bandes, beschriftet mit SC. Sidechain gibt es auf Spuren, nicht auf Gruppen und Master. Wie Sie einen AUX-Bus anlegen, steht in {{Kapitel 8}{[Abschnitt 8.5](#k8-5)}}.

**Analyzer:** Er zeigt Sechstel-Oktav-Bandpegel. Das Menü **ANALYZER** bietet:

- Anzeige: **POST** (nach dem EQ), **PRE+POST** (vor dem EQ als Linie, nach dem EQ als Fläche, Anhebung hell, Absenkung Cyan), **OFF** und **SC** (Linie der Sidechain).
- Auflösung: Niedrig (1024) bis Maximal (8192).
- Geschwindigkeit: Sehr langsam bis Sehr schnell.
- Bereich: 60, 90 oder 120 dB.
- Tilt: OFF, 3.0 oder 4.5 dB/oct.
- Freeze (Spitzen halten). Ein blauer Strich am Knopf zeigt, dass Freeze an ist.

Die Legende unten links in der Grafik nennt, was gerade angezeigt wird.

### 9.4 TAME: Resonanz

TAME erkennt störende, schneidende oder dröhnende Einzeltöne und senkt sie nur in dem Moment ab, in dem sie auftreten.

[[IMG:tame.png|Das Modul TAME (Resonanz)]]

Die Grafik zeigt das Eingangsspektrum als Fläche (Frequenzachse oben). Die Absenkung schneidet als Täler von oben in die Fläche unter der Nulllinie. **MAX CUT** ist dort eine gestrichelte Linie, die sich am Griff links ziehen lässt. „MAX“ nennt die größte Absenkung. In der Kopfzeile blättern zwei Pfeilknöpfe links im Preset-Feld durch die Presets.

**Empfindlichkeitsbänder:** Mit bis zu acht Bändern bestimmen Sie, in welchen Frequenzbereichen TAME stärker oder schwächer arbeitet. Formen: Low cut, Low shelf, Bell, Band pass, Band reject, Tilt, High shelf, High cut.

- Doppelklick auf eine freie Stelle legt ein Band an (am linken Rand Low cut, am rechten High cut, sonst Bell). Doppelklick auf einen Bandpunkt schaltet das Band ein oder aus.
- Rechtsklick auf eine freie Stelle: „... hinzufügen“ mit der Form. Rechtsklick auf einen Bandpunkt: Form wählen, „Band umgehen“ bzw. „Band einschalten“, „Band löschen“.
- Für das gewählte Band erscheint in der Grafik ein Bandfeld: Ein/Aus, die acht Formen, **FREQ**, **DEPTH** und je nach Form **Q** oder **SLOPE**, dazu ein Papierkorb.{{ Das Mausrad über einem Punkt ändert Q bzw. SLOPE.}{}}

| Regler          | Bereich        | Funktion                                                          |
|-----------------|----------------|-------------------------------------------------------------------|
| DEPTH           | 0 bis 10       | Stärke der Absenkung                                              |
| DETAIL          | 0 bis 10       | Wie fein einzelne Töne getrennt werden                            |
| ATTACK, RELEASE | 0 bis 10       | Ansprech- und Rücklaufzeit                                        |
| TILT, LO und HI | 0,1 bis 10     | DETAIL, ATTACK und RELEASE für tiefe und hohe Frequenzen getrennt |
| MAX CUT         | OFF bis 24 dB  | Größte Absenkung                                                  |
| WET TRIM        | -18 bis +18 dB | Pegel des bearbeiteten Signals                                    |
| MIX             | 0 bis 100      | Anteil des bearbeiteten Signals                                   |
| OUT             | -18 bis +18 dB | Ausgangspegel                                                     |

Die Gruppen heißen AMOUNT (DEPTH, DETAIL), TIME (ATTACK, RELEASE), TILT, SCALE (MAX CUT, WET TRIM) und OUTPUT (MIX, OUT).

Chipleiste: **SOFT** / **HARD** (sanfte oder kräftige Arbeitsweise), **BYPASS** (wie der Ein/Aus-Knopf), **DELTA** (spielt nur das Entfernte ab), **LOW LATENCY** und der Anzeigebereich. Die Infozeile nennt die Latenz. Ohne LOW LATENCY kann dort der Zusatz „Low Latency, solange die Spur abgehört wird“ stehen.

Es gibt 15 Werks-Presets in den Kategorien Allgemein, Sprache, Mischung und Musik, zum Beispiel „Stimme - Ausgangspunkt“.

### 9.5 DES: De-Esser

Der De-Esser macht scharfe S-, Sch- und Z-Laute weicher, ohne die Stimme dumpf klingen zu lassen. Das Fenster heißt DE-ESS.

[[IMG:deesser.png|Das Modul DE-ESS]]

In der Chipleiste unter der Grafik stehen die Umschalter **SINGLE VOCAL** / **ALLROUND** (einzelne Stimme oder gemischtes Material) und **WIDE** / **SPLIT** (das ganze Signal absenken oder nur den scharfen Frequenzbereich).

Die Grafik hat zwei Teile. Links zeigt **DETECTOR BAND** den Frequenzbereich, auf den der De-Esser reagiert (bei SPLIT: DETECTOR BAND - SPLIT REDUCTION). Die Grenzen lassen sich dort ziehen. Rechts steht der Pegelverlauf: Detektorpegel als Fläche, Eingang als Linie, Absenkung in Cyan. Der Threshold ist eine Linie, die sich ziehen lässt. Rechts daneben zeigen DET und GR den Detektorpegel und die Absenkung.

| Regler    | Bereich                  | Funktion                           |
|-----------|--------------------------|------------------------------------|
| THRESHOLD | -INF bis 0 dB            | Einsatzschwelle                    |
| RANGE     | 0 bis 24 dB              | Größte Absenkung                   |
| HIGH-PASS | 2 bis 20 kHz             | Untere Grenze des Detektorbands    |
| LOW-PASS  | 2 bis 20 kHz             | Obere Grenze des Detektorbands     |
| LOOKAHEAD | 0 bis 15 ms, ON oder OFF | Greift bereits kurz vor dem S-Laut |

Die Gruppen heißen LEVEL, DETECTOR und TIME. **TRIGGER** und **REMOVED** oben in der linken Grafik spielen das Signal ab, auf das der De-Esser reagiert, bzw. das Entfernte. Während des Abhörens steht der jeweilige Hinweis in der Grafik. Die Infozeile nennt die Latenz, die gerade gilt. Im Assist-Modus richtet sich RANGE auf Sprecher- und O-Ton-Spuren nach der gemessenen Stimme, auf allen anderen Spuren steht RANGE fest auf 2 dB. In der Grundeinstellung ist der De-Esser in diesem Modus nur auf Sprecher- und O-Ton-Spuren eingeschaltet. Es gibt acht Werks-Presets in den Kategorien Stimme und Mischung, zum Beispiel „Männerstimme - Breitband“.

### 9.6 CMP: Kompressor

Der Kompressor gleicht laute und leise Stellen an, damit die Stimme gleichmäßig und präsent klingt. Das Fenster heißt COMP.

[[IMG:comp.png|Das Kompressor-Modul mit Kennlinie und Pegelverlauf]]

In der Chipleiste unter der Grafik wählen Sie die Arbeitsweise: **SMOOTH** (weich, am Mittelwert orientiert), **CLEAN** (spitzenorientiert, für Sprache) oder **BUS** (spitzenorientiert, Stereo gekoppelt, für Gruppen und Master). Die Infozeile daneben beschreibt, was in der gewählten Arbeitsweise fest eingestellt ist.

Die Grafik zeigt links die Kennlinie (TRANSFER CURVE). Rechts läuft der Pegelverlauf: Eingang als Fläche, Ausgang als Linie, Pegelreduktion in Cyan. Der Threshold ist eine Linie mit ihrem Wert und lässt sich in der Grafik ziehen. Rechts zeigen IN, OUT und GR die Pegel.

| Regler    | Bereich                | Funktion                         |
|-----------|------------------------|----------------------------------|
| THRESHOLD | -60 bis 0 dB           | Pegel, ab dem komprimiert wird   |
| RATIO     | 1:1 bis 100:1          | Stärke der Kompression           |
| KNEE      | 0 bis 24 dB            | Weicher oder harter Einsatz      |
| RANGE     | 0 bis 60 dB (60 = OFF) | Größte Pegelreduktion            |
| ATTACK    | 0,1 bis 250 ms         | Ansprechzeit                     |
| RELEASE   | 5 ms bis 2,5 s, AUTO   | Rücklaufzeit                     |
| HOLD      | 0 bis 500 ms           | Haltezeit vor dem Rücklauf       |
| MAKEUP    | -12 bis +24 dB, AUTO   | Gleicht die Pegelreduktion aus   |
| MIX       | 0 bis 100 %            | Anteil des komprimierten Signals |

Die Gruppen heißen LEVEL, TIME und OUTPUT. HOLD und RANGE wirken nur bei CLEAN und BUS. Bei SMOOTH zeigen sie keinen Wert. **AUTO** unter RELEASE passt die Rücklaufzeit dem Material an. Bei SMOOTH bewegt sie sich zwischen dem 0,75- und dem 1,5-Fachen des eingestellten Werts, die Skalenenden des Reglers zeigen diesen Bereich. **AUTO** unter MAKEUP gibt es bei CLEAN und BUS. Der Knopf zeigt den Ausgleich in dB.

Der Preset-Knopf in der Kopfzeile nennt das Preset, dem die Einstellung entspricht. Steht ein Sternchen dahinter, sind Ratio und Threshold aus der Stimme gemessen. Ein Preset setzt Arbeitsweise, Ratio, Knee, Zeiten und Mix, aber nicht Threshold und Makeup. Werks-Presets für Spuren: Sprache - Broadcast, Sprache - sanft, Musik - Bus-Glue, Musik - dichtes Bett, Atmo - Fläche, Effekte - Spitzen abfangen. Für Gruppen und Master: Master - Glue, Master - Dichte, Master - Spitzenkontrolle, Gruppe - Dialog, Gruppe - Musik. „Werte des AUTO MIX“ stellt die Einstellung der Automatik wieder her.

### 9.7 BRTH: De-Breath

De-Breath senkt Atemgeräusche zwischen den Sätzen ab, ohne die Sprache zu verändern. Die Atmer werden am Klang erkannt, nicht allein an der Lautstärke. Das Fenster heißt DE-BREATH.

[[IMG:debreath-2.png|Das Modul DE-BREATH mit Übersicht und Lupe]]

Die Grafik zeigt oben die ganze Spur und darunter eine Lupe um den Abspielkopf mit der Wellenform vor und nach der Bearbeitung. Die Legende unterscheidet „Aufnahme“, „Abgesenkt“ und „Unsicher“.

- Ein Klick auf einen erkannten Atmer entfernt ihn aus der Bearbeitung, ein weiterer Klick nimmt ihn wieder auf.
- Ein Klick auf einen unsicheren Atmer senkt ihn ab.
{{- Mit gedrückter Alt-Taste ziehen Sie über einen Atmer und markieren ihn von Hand.

Fährt die Maus über einen Atmer, nennt ein Hinweis seinen Zustand und was ein Klick bewirkt.}{- Mit angeschlossener Tastatur: Halten Sie Alt und ziehen Sie über einen Atmer, um ihn von Hand zu markieren.}}

Chipleiste: Die Empfindlichkeit schaltet mit jedem Klick weiter: **NORMAL**, **THOROUGH** (nimmt auch kurze und leise Atmer), **CAREFUL** (senkt nur eindeutige Atmer ab). Im Assist-Modus steht sie fest auf NORMAL. **BREATHS ONLY** spielt nur die Atmer ab, nur in der Abhöre und nie im Export. Die Infozeile nennt die Latenz (0 ms) und zum Beispiel „12 Atmer gefunden, 2 von Hand, 1 unsicher“.

In der Gruppe **REDUCTION** stellt **RANGE** ein, wie weit jeder erkannte Atmer abgesenkt wird (0 bis 24 dB, Grundeinstellung 12 dB). Ein Doppelklick auf den Regler öffnet ein Eingabefeld. Die Gruppe **HELP** fasst die Bedienung zusammen.

De-Breath wirkt dort, wo BRTH in der Kette steht (Standard: hinter dem Kompressor). Es wirkt bei Wiedergabe und Export, aber nicht während der Aufnahme. Die Taste BRTH gibt es auf jeder Spur. Im Assist-Modus schaltet sie De-Breath ein und aus; in der Grundeinstellung ist es auf Sprecherspuren eingeschaltet und auf Zuspielspuren ausgeschaltet.

### 9.8 SAT: Saturate

Saturate fügt eine Sättigung hinzu, wie sie eine Röhre oder ein Tonband erzeugt. Das Modul wirkt nur im Manual-Modus und ist in der Grundeinstellung ausgeschaltet. Das Fenster heißt SATURATE.

[[IMG:sat-2.png|Das Modul SATURATE mit Kennlinie und Spektrum]]

In der Chipleiste unter der Grafik wählen Sie **TUBE** oder **TAPE**, jeweils kombinierbar mit **WARM**. Die Grafik zeigt links die Kennlinie (TRANSFER CURVE) und rechts das Spektrum, den Eingang (IN) als Linie und den Ausgang (OUT) als Fläche. Rechts zeigen IN und OUT den Spitzenpegel. Über 0 dBFS wird die Anzeige rot.

| Regler | Bereich        | Funktion                       |
|--------|----------------|--------------------------------|
| DRIVE  | 0 bis 100      | Stärke der Sättigung           |
| MIX    | 0 bis 100      | Anteil des gesättigten Signals |
| OUTPUT | -24 bis +24 dB | Ausgangspegel                  |

Die Gruppen heißen AMOUNT (DRIVE, MIX) und OUTPUT. Unter DRIVE steht, wie stark sich der Pegel bei leisem Signal ändert, zum Beispiel „Pegel +1.5 dB“. Die Infozeile nennt die Latenz. Es gibt neun Werks-Presets in den Kategorien Allgemein, Röhre, Band und Warm, zum Beispiel „Sauber“ oder „Röhre - sanfte Färbung“.

### 9.9 REV: Hall

Der Hall setzt eine Stimme in einen Raum, von der kleinen Sprecherkabine bis zur großen Halle. Er wirkt nur im Manual-Modus und ist das letzte Glied der Kette. Eine Sprecherspur wird ab dem Hall stereo, und der Nachhall ist im Export enthalten. Das Fenster heißt REVERB.

[[IMG:rev-2.png|Das Hall-Modul (REVERB)]]

In der Kopfzeile stehen der Ein/Aus-Knopf (wie die Taste REV im Kanalzug), das Preset-Menü und **Speichern**. Speichern legt die aktuelle Einstellung als eigenes Preset ab.

Die Grafik zeigt das Spektrum des Ausgangs und die Kurven der Bänder. Mit den Reitern **DECAY TIME** und **POST EQ** wählen Sie, welche Bänder Sie bearbeiten. Ein Klick in die Grafik legt ein Band an. Jeder Reiter hat bis zu sechs Bänder. Ein Band hat Ein/Aus, Form, **FREQ**, **Q** und

- bei DECAY TIME **RATE**: ändert die Nachhallzeit in diesem Frequenzbereich (Formen Bell, Low Shelf, High Shelf, Notch);
- bei POST EQ **GAIN** und die Flankensteilheit: ändert den Klang des Halls (Formen Bell, Low Shelf, Low Cut, High Shelf, High Cut).

| Regler       | Bereich      | Grundeinstellung | Funktion                            |
|--------------|--------------|------------------|-------------------------------------|
| DISTANCE     | 0 bis 100 %  | 50 %             | Wahrgenommene Entfernung der Stimme |
| BRIGHTNESS   | 0 bis 100 %  | 50 %             | Hell oder dunkel                    |
| CHARACTER    | 0 bis 100 %  | 30 %             | Klangfarbe des Raums                |
| SPACE        | 0,2 bis 10 s | 2,5 s            | Nachhallzeit, Größe des Raums       |
| DECAY RATE   | 50 bis 200 % | 100 %            | Geschwindigkeit des Ausklingens     |
| STEREO WIDTH | 0 bis 120 %  | 70 %             | Stereobreite                        |
| MIX          | 0 bis 100 %  | 30 %             | Anteil des Halls                    |
| PREDELAY     | 0 bis 500 ms | 0 ms             | Abstand zwischen Stimme und Hall    |

Die Gruppen heißen ROOM (DISTANCE, BRIGHTNESS, CHARACTER), DECAY (SPACE, DECAY RATE) und OUTPUT (STEREO WIDTH, MIX). Unten stehen INPUT und OUTPUT (-60 bis +12 dB) mit je einem PAN. Es gibt 29 Werks-Presets in den Gruppen Ambience, Small, Medium, Large, Very Large und Voice, zum Beispiel Vocal Booth, Narrator Polish und Radio Studio.

{{## 10 Plugins und Insert-Slots

In die Insert-Slots laden Sie Plugins anderer Hersteller in den Formaten Audio Unit (AU, auch AUv3) und VST3. Instrumente werden nicht angeboten. Plugins sind nur im Manual-Modus aktiv. Im Assist-Modus sind die Slots zwar sichtbar, aber ohne Wirkung.

Jede Spur, jede Gruppe, jeder AUX-Bus und der Master haben je fünf Slots, der CUE-Kanalzug hat einen. Die Plugins arbeiten in der Reihenfolge von oben nach unten und folgen auf die eingebauten Module.

### 10.1 Plugin einsetzen

1.  Klicken Sie auf einen leeren Slot. Die Auswahl öffnet sich, sortiert nach Herstellern.
2.  Wählen Sie das Plugin. Das Plugin-Fenster öffnet sich sofort.

### 10.2 Bedienung am Slot

| Bedienung                      | Funktion                                                          |
|--------------------------------|-------------------------------------------------------------------|
| Klick auf den Namen            | Plugin-Fenster öffnen                                             |
| Ein/Aus-Symbol oder Cmd+Klick  | Bypass (Plugin umgehen)                                           |
| x beim Überfahren mit der Maus | Plugin entfernen (Cmd+Z stellt es wieder her)                     |
| Rechtsklick                    | Menü mit Editor öffnen, Bypass, Entfernen und Plugins neu suchen... |

Die Taste **BYP** rechts in der Überschrift **INSERTS** eines Spur-Kanalzugs umgeht alle Plugins auf einmal ([Abschnitt 8.2](#k8-2)). Plugins auf Spuren können auf eine Sidechain hören ([Abschnitt 8.6](#k8-6)).

Ist ein Plugin-Fenster im Vordergrund, gibt die App die Leertaste (Play/Stop), die Taste R (Aufnahme) und Pos1 weiterhin an den Transport weiter.

### 10.3 Plugin-Liste und neuer Scan

Beim Start prüft die App die installierten Plugins. Jedes Plugin wird dabei in einem eigenen Hilfsprozess getestet. Stürzt ein Plugin ab, kommt es auf eine Sperrliste und gefährdet die App nicht. Nach der Installation neuer Plugins oder einem Plugin-Update wählen Sie im Slot-Menü **Plugins neu suchen...**. Dabei wird auch die Sperrliste geleert, und nicht mehr vorhandene Plugins verschwinden aus der Liste.

Die Verzögerung (Latenz) von Plugins wird automatisch ausgeglichen, auch auf Gruppen, AUX-Bussen und Master und über alle Wege, die Ausgänge und Sends bilden.

}{}}## 11 Automation

Automation zeichnet Reglerbewegungen auf und spielt sie bei jeder Wiedergabe ab. So wird zum Beispiel eine Stelle automatisch leiser und eine andere lauter. Automation steht im Manual-Modus zur Verfügung. Im Assist-Modus zeigt die Taste AUTO in Grau.

### 11.1 Automatisierbare Parameter

- Lautstärke (Fader) auf Spuren, Gruppen, AUX-Bussen, VCAs und Master
- Pan
- Mute
{{- **Plugin-Parameter:** jeder Regler eines Plugins, den Sie während der Aufzeichnung bewegen, auf Spuren ebenso wie auf Gruppen, AUX-Bussen und Master

Der CUE-Kanalzug hat keine Automation.
}{}}
### 11.2 Automationsmodi

Den Modus wählen Sie über die Automationstaste im Kanalzug. Bezeichnungen und Verhalten entsprechen den gängigen DAWs:

| Modus         | Farbe      | Verhalten                                                                                                                            |
|---------------|------------|--------------------------------------------------------------------------------------------------------------------------------------|
| READ          | grau       | Spielt die Kurve ab. Der Fader lässt sich trotzdem bewegen, eine Marke zeigt den Wert der Automation.                                |
| TOUCH         | hellblau   | Schreibt nur, solange der Regler berührt wird. Nach dem Loslassen kehrt er innerhalb von 0,25 Sekunden zur vorhandenen Kurve zurück. |
| LATCH         | dunkelblau | Schreibt ab der ersten Berührung und hält den letzten Wert bis STOP.                                                                 |
| WRITE         | rot        | Schreibt ab PLAY durchgehend, auch ohne Berührung. Nach einem Durchgang schaltet die Spur automatisch auf TOUCH.                     |
| TRIM (Zusatz) | gelb       | Schreibt keine absoluten Werte, sondern eine Korrektur der vorhandenen Kurve, zum Beispiel ein gesamtes Ducking 2 dB tiefer.         |

Mute-Automation: In **TOUCH** wirkt die Mute-Taste wie ein Taster und schaltet stumm, solange sie gedrückt ist. In **WRITE** wird ab dem Start geschrieben, in **LATCH** bis STOP.

### 11.3 Automation in der Zeitleiste

Im Spurkopf schalten Sie die Ansicht zwischen Wellenform und Volume um.{{ Alt+Klick schaltet alle Spuren um.}{}} In der Ansicht Volume sehen Sie die Kurve und können Punkte setzen, verschieben und {{löschen (auswählen und Entf drücken).}{durch Doppeltippen löschen.}} Auch das Ducking des AUTO MIX ist hier als Kurve zu sehen.

Die Gruppen, die AUX-Busse und der Master können unter den Spuren je eine eigene Bahn zeigen. Ab Werk sind diese Bahnen ausgeblendet. Der Knopf **BUS** über den Spurköpfen öffnet ein Menü, in dem Sie jede Bahn einzeln ein- oder ausblenden. Die Auswahl wird im Projekt gespeichert. Im Manual-Modus {{bearbeiten Sie in der Bahn die Lautstärke-Kurve oder über **Parameter wählen ...** einen Parameter eines Plugins auf dem Bus.}{bearbeiten Sie in der Bahn die Lautstärke-Kurve.}} Im Assist-Modus zeigt sie die Lautstärke-Kurve nur an. Ein Stern hinter dem Namen zeigt, dass der Bus Automation trägt. Eine ausgeblendete Bahn wirkt weiter. **Alle einblenden** zeigt alle an.

Die Automationsmodi werden mit dem Projekt gespeichert.

## 12 Export

Mit **EXPORT** in der Transportleiste erzeugen Sie die Lieferdateien: die fertige Mischung, {{auf Wunsch die Stimme als eigene Datei, das Video mit neuem Ton oder ein MXF für den Sendebetrieb.}{auf Wunsch die Stimme als eigene Datei oder das Video mit neuem Ton.}} Alle Dateien landen in einem eigenen Lieferordner, vorhandene Dateien werden nicht überschrieben.

### 12.1 Ablauf

1.  Im Assist-Modus **AUTO MIX** ausführen ([Kapitel 7](#k7)), im Manual-Modus die Mischung fertigstellen.
{{2.  **EXPORT** drücken. Das Export-Fenster öffnet sich.}{2.  **EXPORT** antippen. Das Export-Fenster öffnet sich. Ohne Abo öffnet sich die Seite **Abo**; dort exportieren Sie die geschnittenen Spuren ohne Bearbeitung ([Abschnitt 1.4](#k1-4)).}}
3.  Im Feld **Name** einen Namen für die Lieferung eintragen. Bleibt es leer, wird der Projektname verwendet. Darunter zeigt die Zeile „Ordner und Dateien:“, wie der Lieferordner und die Dateien heißen werden.
4.  Auswählen, welche Dateien entstehen sollen ([Abschnitte 12.2](#k12-2), [12.4](#k12-4) und [12.8](#k12-8)). Soll nur ein Teil des Projekts geliefert werden, setzen Sie den Haken in der Gruppe **BEREICH** ([Abschnitt 12.7](#k12-7)).
{{5.  **EXPORT** klicken oder Return drücken.}{5.  **EXPORT** antippen.}} Steht **Ziel** auf „Bei jedem Export fragen“, wählen Sie jetzt den Zielordner, sonst schreibt die App direkt in das gewählte Ziel.

Statt sofort zu exportieren, können Sie mit **Zur Warteschlange** mehrere Exporte sammeln und nacheinander ausführen lassen ([Abschnitt 12.9](#k12-9)).

Das Export-Fenster ist in Gruppen gegliedert: **NAME UND ZIEL**, **BEREICH**, **VIDEO**, **AUDIO**, **FÜR ANDERE PROGRAMME** und **LAUTHEIT**. Ist ein Haken gesperrt, steht der Grund daneben, zum Beispiel {{„Kein Video im Projekt“, „Bereich gesetzt - nur Ton“ oder „Nur bei MXF-Quelle“.}{„Kein Video im Projekt“ oder „Bereich gesetzt - nur Ton“.}}

{{**Ziel:** In der Zeile **Ziel** des Export-Fensters wählen Sie „Bei jedem Export fragen“, eines der zuletzt benutzten Ziele oder **Ordner wählen ...**, zum Beispiel einen Ordner auf einem Server. Das Ziel wird im Projekt gespeichert und damit auch in Vorlagen. Ist es beim Export nicht erreichbar, etwa weil das Server-Laufwerk nicht verbunden ist, oder fehlen Schreibrechte, bricht der Export mit einer Meldung ab, statt die Dateien an einem anderen Ort abzulegen. Im Fenster steht dann „Ziel nicht erreichbar - ist der Server verbunden?“.

}{**Ziel:** In der Zeile **Ziel** des Export-Fensters wählen Sie „Bei jedem Export fragen“ oder **Ordner wählen ...**, zum Beispiel einen Ordner in iCloud Drive, auf einem USB-Stick oder im Ordner der App. Die App merkt sich den Ordner auch nach einem Neustart. Ist er nicht mehr erreichbar, etwa weil der USB-Stick fehlt, steht das im Fenster; stecken Sie ihn an oder wählen Sie den Ordner neu. Das Ziel wird im Projekt gespeichert.

}}Im Zielordner entsteht ein Unterordner mit dem Liefernamen. Die Dateien heißen zum Beispiel `Beitrag_2026-11-19_v1_mix.wav` und `Beitrag_2026-11-19_v1_voice.wav`. Bei jedem weiteren Export steigt die Versionsnummer (v2, v3 usw.).

### 12.2 Audio

| Zeile                                      | Inhalt                                                                                                 | Grundeinstellung |
|--------------------------------------------|--------------------------------------------------------------------------------------------------------|------------------|
| Audio-Mix                                  | Fertige Mischung (Stereo oder Mono)                                                                              | ein, WAV 24 Bit  |
| Sprecher-Stem                              | Nur die Stimme bzw. Stimmen, zum Beispiel für eine spätere Neumischung                                 | aus              |
| Jede Spur einzeln (eine Datei je Spur, vor Gruppen und Master) | Eine Datei je Spur mit Fader, Pan und Automation der Spur, aber ohne Gruppen, Master und Normalisierung. Format wie beim Sprecher-Stem | aus |

{{Verfügbare Formate: WAV, AIFF, AAC (.m4a), MP3, MP2 (.mp2), MP2 (.wav), FLAC und Opus.}{Verfügbare Formate: WAV, AIFF, AAC (.m4a) und FLAC. MP3, MP2 und Opus schreibt nur die Mac-Fassung; dafür übergeben Sie das Projekt an den Mac ([Abschnitt 15.9](#k15-9)).}}

| Einstellung                   | Auswahl                                 | Einschränkung                                   |
|-------------------------------|-----------------------------------------|-------------------------------------------------|
{{| Abtastrate                    | Projekt, 44,1, 48, 88,2 oder 96 kHz     | MP2 und MP3 höchstens 48 kHz, Opus immer 48 kHz |}{| Abtastrate                    | Projekt, 44,1, 48, 88,2 oder 96 kHz     |                                                 |}}
| Bittiefe (WAV, AIFF, FLAC)    | 16 Bit mit Dither, 24 Bit, 32 Bit Float | FLAC höchstens 24 Bit                           |
{{| Bitrate (MP3, AAC, MP2, Opus) | 128, 192, 256 oder 320 kbit/s           | 384 kbit/s nur bei MP2                          |}{| Bitrate (AAC)                 | 128, 192, 256 oder 320 kbit/s           | Mono höchstens 256 kbit/s                       |}}

**Mono:** In der Zeile **Audio-Mix** wählen Sie rechts neben dem Format **Stereo** oder **Mono**. Die Mono-Datei hat einen Kanal und enthält den Mittelwert aus linkem und rechtem Kanal der fertigen Mischung. Was in der Mitte steht, etwa die Stimme, klingt auf zwei Lautsprechern so laut wie in der Stereomischung. Ein Messgerät, das die Datei allein misst, zeigt 3 LU weniger als das Ziel. Die Meldung nach dem Export sagt das dazu. Breite Stereoanteile verlieren in Mono an Pegel. Ab 1 LU Unterschied meldet die App, um wie viel die Mono-Mischung leiser ist als die Stereomischung.{{ Für Mono gelten kleinere Bitraten: MP2 höchstens 192 kbit/s, AAC und Opus höchstens 256 kbit/s. Apple Podcasts nimmt Mono-Dateien laut eigenen Vorgaben nur als MP3 an.}{}}

WAV-Dateien erhalten einen Zeitstempel nach dem BWF-Standard, ausgehend vom Startzeitcode des Projekts.

**Jede Spur einzeln:** Die Dateien liegen im selben Lieferordner und tragen die Spurnummer und den Spurnamen, zum Beispiel `Beitrag_2026-12-04_v1_01_Sprecher.wav`. Alle Dateien sind gleich lang und beginnen am Anfang der Zeitleiste. Sie lassen sich deshalb in einem anderen Programm direkt untereinander anlegen. Die Spurdateien werden nicht begrenzt. Liegt eine Spur über 0 dBFS, meldet die App nach dem Export, dass Spurdateien übersteuern. Wählen Sie dann beim Sprecher-Stem WAV mit 32 Bit Float.

{{Die Schnittliste für andere DAWs steht in der Gruppe **FÜR ANDERE PROGRAMME** ([Abschnitt 12.8](#k12-8)).}{Die Musikmeldung steht in der Gruppe **FÜR ANDERE PROGRAMME** ([Abschnitt 12.8](#k12-8)).}}

### 12.3 Normalisieren

Der Haken „Auf -23 LUFS (...) normalisieren“ bringt die Datei auf die Ziel-Lautheit des Profils und begrenzt die Spitzen mit einem True-Peak-Limiter. Der Wert in der Beschriftung richtet sich nach dem Profil. Beim Profil Studio 0 dB wird stattdessen auf einen Spitzenpegel von 0 dBTP normalisiert.

- Im Assist-Modus normalisiert bereits der AUTO MIX. Der Export gibt die fertige Mischung aus.
- Im Manual-Modus wird nur normalisiert, wenn der Haken gesetzt ist. Eine Zeile im Fenster nennt, wie weit die Datei dann von Ihrer Abhöre abweicht.
- Der Haken gilt jeweils nur für den aktuellen Export.
- Zusätzlich können Sie „Lautheitsumfang begrenzen (LRA auf 6 LU, Mehrband)“ wählen. Diese Option verringert große Lautstärkeschwankungen.

{{### 12.4 Video und MXF

In der Gruppe **VIDEO** wählen Sie **Video (MOV/MP4)** oder **MXF (Broadcast)**. Aktiv ist jeweils die Option, die zum geladenen Video passt. Das Bild wird unverändert übernommen und der neue Ton eingesetzt. Ist ein Bereich gewählt ([Abschnitt 12.7](#k12-7)), sind beide Optionen gesperrt. Das Einbetten des Videos lässt sich im Fortschrittsfenster mit **Abbrechen** stoppen: Die angefangene Videodatei wird entfernt, die schon geschriebenen Tondateien bleiben.

Beim MXF gibt es zusätzliche Einstellungen:

- **Delivery-Profil:** EBU R128, US ATSC - IT 8, Stereo, DE ARD/ZDF - HDF01a, JP ARIB - RDD9, FR CST - AS-10. Ist das Normalisieren eingeschaltet ([Abschnitt 12.3](#k12-3)), richtet sich das Lautheitsprofil beim MXF-Export nach dem Delivery-Profil. Im Fenster steht dann „Lautheitsprofil folgt dem Delivery-Profil: ...“, und die Zeile zum Normalisieren nennt bereits das neue Ziel. Die App stellt das Lautheitsprofil des Projekts beim Export entsprechend um und nennt die Umstellung in der Meldung nach dem Export. Mit Widerrufen nehmen Sie die Umstellung zurück. Pegel der Takes, AUTO-MIX-Linien und Clip-Gain bleiben dabei unverändert.
- **Spurzahl:** 8 oder 16 Tonspuren. Die Delivery-Profile JP ARIB - RDD9 und FR CST - AS-10 erlauben nur 8 Tonspuren. Bei ihnen stellt die App auf 8 und meldet das.
- Preset für die Tonspuren, zum Beispiel „Mischung 1+2, Sprecher 7+8“. Unter „Eigene Presets“ stehen Ihre gespeicherten Belegungen.
- **Tonspurbelegung:** Für jede Spur (T1 bis T8 bzw. T16) legen Sie fest, was darauf liegt (Mischung L oder R, Sprecher, stumm oder ein Kanal der Quelle). Die Bezeichnung einer Spur ist nur ein Name und ändert ihren Inhalt nicht.

Mit **Belegung als Preset speichern...** in der Liste der Presets speichern Sie die aktuelle Belegung unter einem Namen. Gespeichert werden die Spurzahl sowie Inhalt und Bezeichnung jeder Spur.

Neben dem MXF entsteht automatisch ein Belegungsblatt (`<Name>_tracks.txt`), das die tatsächliche Tonspurbelegung beschreibt.

}{### 12.4 Video

In der Gruppe **VIDEO** wählen Sie **Video (MOV/MP4)**. Das Bild wird unverändert übernommen und der neue Ton eingesetzt. Ist ein Bereich gewählt ([Abschnitt 12.7](#k12-7)), ist die Option gesperrt. Das Einbetten des Videos lässt sich im Fortschrittsfenster mit **Abbrechen** stoppen: Die angefangene Videodatei wird entfernt, die schon geschriebenen Tondateien bleiben. Ein MXF für den Sendebetrieb schreibt nur die Mac-Fassung.

}}### 12.5 Podcast: Kapitel und Folgen-Angaben

Einen neuen Podcast beginnen Sie mit **DATEI** \> **Neu aus Vorlage** \> **Podcast (4 Spuren, -16 LUFS)**. Das Projekt hat dann je eine Spur für Sprecher, O-Ton, Atmo und Musik, das Lautheitsprofil Podcast und die Mischart Podcast / Talk. Der Skript-Editor ist eingeblendet, Video und Prompter sind ausgeblendet.

1.  Abspielkopf an den Anfang des Kapitels setzen und im Menü **MARKER** unter der Zeitleiste {{**Kapitel am Abspielkopf setzen** wählen (Cmd+Shift+Return).}{**Kapitel am Abspielkopf setzen** wählen.}} Das geht auch während der Wiedergabe.
2.  Titel eintragen: Das Kapitel erscheint als violettes Lesezeichen im Lineal. Ein Klick auf die Beschriftung öffnet das Titelfeld, Ziehen am Lesezeichen verschiebt das Kapitel, ein Doppelklick darauf löscht es. Kapitel ohne Titel werden nicht exportiert. Bild und Link tragen Sie im Fenster Kapitel ein {{(**MARKER** \> **Kapitel bearbeiten...**, Cmd+Shift+K)}{(**MARKER** \> **Kapitel bearbeiten...**)}}.
3.  Unter **PROJEKT...** \> FOLGE Titel, Autor, Sendung, Kommentar und Titelbild eintragen. Das Titelbild muss quadratisch sein und 1400 bis 3000 Pixel groß, Kapitelbilder mindestens 600 Pixel.

Das Export-Fenster zeigt unter FOLGE den Titel und die Zahl der Kapitel {{und sagt, wohin sie geschrieben werden. Titel, Titelbild und Kapitel trägt nur das Format MP3.}{und sagt, wohin sie geschrieben werden.}} Solange das Projekt noch nicht gespeichert ist, schlägt das Fenster den Titel der Folge als Dateinamen vor. {{Beim Export erhält die Mischung ID3-Angaben und Kapitel. Zusätzlich entsteht eine Kapiteldatei}{In der Tondatei selbst stehen Titel, Titelbild und Kapitel nur beim Format MP3, das die Mac-Fassung schreibt. Beim Export entsteht aber eine Kapiteldatei}} `<Name>-chapters.json` nach dem Standard Podcasting 2.0 samt Kapitelbildern. Ab drei Kapiteln entsteht außerdem `<Name>-youtube-chapters.txt` mit Zeitmarken und Titeln zum Einfügen in die Videobeschreibung bei YouTube. Das erste Kapitel steht dort auf 00:00. YouTube verlangt mindestens drei Kapitel von je mindestens 10 Sekunden. Ist ein Kapitel kürzer, entsteht die Datei nicht, und die Meldung nach dem Export nennt den Grund. Kapitel, Kapiteldatei und YouTube-Liste entstehen nur, wenn der **Audio-Mix** exportiert wird.

**Kapitel aus einer MP3:** Importieren Sie eine MP3 mit Kapiteln als erstes Material in ein leeres Projekt, übernimmt die App die Kapitel mit Titel, Bild und Link, dazu Titel, Autor und Sendung. So lässt sich eine fertige Folge weiterbearbeiten. Enthält das Projekt schon Material, werden die Kapitel zu Marken.

### 12.6 Untertitel und Transkript

Untertitel exportieren Sie im Skript-Editor (Taste **SKRIPT**) mit **TEXT EXPORT**. Zur Auswahl stehen SubRip (.srt), WebVTT (.vtt), Klartext (.txt) und JSON (Podcast 2.0). Im selben Menü stehen zwei Schalter. **Sprechernamen** (ab Werk an) schreibt die Namen der Sprecher in Klartext und Untertitel: in SubRip vor den Text, sobald ein anderer Sprecher beginnt, in WebVTT als Sprecher-Kennzeichnung je Untertitel. Untertitel nennen Namen nur, wenn mehr als ein Sprecher vorkommt. **Zeitmarken im Text** (ab Werk aus) setzt im Klartext vor jeden Absatz die Zeit, zum Beispiel `[00:01:35]`. Die Absätze sind dieselben wie im Skript-Editor. Text von stummen Takes und Spuren fehlt in der Datei, auch wenn ein Solo auf einer anderen Spur sie stumm schaltet. Das Menü nennt die betroffenen Spuren vor dem Export.

### 12.7 Nur einen Bereich exportieren

Statt des ganzen Projekts können Sie den Bereich im Lineal exportieren ([Abschnitt 4.3](#k4-3)):

1.  Im Lineal einen Bereich setzen.
2.  Im Export-Fenster in der Gruppe **BEREICH** den Haken „Nur der Bereich im Lineal: ...“ setzen. Dahinter stehen Anfang und Ende des Bereichs als Zeit ab dem Startzeitcode. Ist **LOOP** eingeschaltet, ist der Haken bereits gesetzt.
3.  **EXPORT** klicken.

Ist kein Bereich gesetzt, lautet der Haken „Nur ein Bereich (zuerst einen Bereich im Lineal setzen)“ und lässt sich nicht wählen.

- Ein Bereich liefert nur Ton. {{Video, MXF, Schnittliste und AAF sind dann gesperrt, weil sie das ganze Projekt beschreiben.}{Das Video ist dann gesperrt, weil es das ganze Projekt braucht.}}
- Geschnitten wird die fertige Mischung, also genau das, was Sie an dieser Stelle hören, einschließlich eines Nachhalls, der vor dem Bereich beginnt. Über das Bereichsende hinaus klingt nichts aus.
- Die Lautheit und das Normalisieren beziehen sich auf das ganze Programm, nicht auf den Ausschnitt. Die Meldung nach dem Export weist darauf hin.
- Der Name von Mischung und Sprecher-Stem enthält den Bereich, zum Beispiel `_range-10h00m05s-10h00m35s`. So sieht eine Teillieferung nie wie die vollständige aus.
- **Jede Spur einzeln** und die Musikmeldung berücksichtigen nur den Bereich.

{{Ein Export über Stream Deck oder OSC liefert immer das ganze Projekt, auch wenn im Lineal ein Bereich gesetzt ist.

}{}}{{### 12.8 Für andere Programme: Schnittliste, AAF und Musikmeldung}{### 12.8 Für andere Programme: Musikmeldung und Cart-Daten}}

In der Gruppe **FÜR ANDERE PROGRAMME** wählen Sie Beilagen zur Lieferung.

| Haken                                          | Ergebnis                                                                           | Voraussetzung                     |
|------------------------------------------------|------------------------------------------------------------------------------------|-----------------------------------|
{{| Schnittliste für andere DAWs (AES31, .adl)     | Schnittliste zum Öffnen des Projekts in einer anderen DAW                          | Projekt gespeichert, kein Bereich |
| Musikmeldung (CSV und PDF)                     | Liste aller Musikstellen als Tabelle (CSV) und als PDF                             | mindestens eine Musikstelle       |
}{| Musikmeldung (CSV)                             | Liste aller Musikstellen als Tabelle (CSV)                                         | mindestens eine Musikstelle       |
}}{{| Projekt für andere DAWs mit Medien (AAF, .aaf) | AAF-Datei mit allen Spuren und Regionen samt einem Ordner mit Kopien der Audiodateien | Projekt gespeichert, kein Bereich |
}{}}| Cart-Daten für die Sendeautomation (in der WAV der Mischung) | Cart-Daten in der WAV-Datei der Mischung {{| **Audio-Mix** als WAV oder MP2 (.wav) |}{| **Audio-Mix** als WAV |}}

{{**Projekt mit Medien (AAF):** Es entstehen die Datei `<Name>.aaf` und daneben der Ordner `<Name>_AAF_Media` mit Kopien der verwendeten Audiodateien. Das AAF verweist auf diese Kopien, der Lieferordner ist also vollständig.

Das AAF enthält:

- jede Spur mit ihren Regionen: Position, Einstieg in die Quelldatei und Länge;
- den Pegel der Regionen samt Clip-Gain-Linie;
- Blenden und Crossfades;
- Startzeitcode und Bildrate des Projekts.

Stereospuren werden als zwei Monospuren (links und rechts) geschrieben. Blendenformen, die AAF nicht kennt, gehen als lineare Blende hinaus.

Nicht im AAF sind Fader, Pan, Automation, Plugins und die eingebaute Bearbeitung (Klangmodule). Gemischt wird im empfangenden Programm. Stummgeschaltete Regionen und Regionen mit einer anderen Abtastrate als das Projekt fehlen. Was ausgelassen oder angepasst wurde, nennt die Meldung nach dem Export, zum Beispiel „AAF geschrieben - 2 Regionen ausgelassen (stumm, ungespeichert oder andere Abtastrate)“. Ist das Projekt noch nicht gespeichert, erscheint „Bitte zuerst das Projekt speichern - das AAF verweist auf seine Audiodateien.“

}{}}**Musikmeldung:** Sie listet jede Musikstelle in zeitlicher Reihenfolge, etwa für die Meldung an eine Verwertungsgesellschaft. Gezählt wird jede Region auf einer Spur mit der Rolle Musik. Stumme oder inaktive Spuren und stumme Regionen fallen heraus. Stummschaltungen durch Automation, Solo anderer Spuren und von anderen Regionen überdeckte Stellen werden nicht berücksichtigt. Die Liste kann deshalb im Zweifel eine Stelle mehr enthalten, als zu hören ist.

| Spalte                                                      | Inhalt                                                                 |
|-------------------------------------------------------------|------------------------------------------------------------------------|
| Nr.                                                         | Laufende Nummer                                                        |
| Titel, Interpret, Komponist, Verlag, Album, ISRC, Copyright | Angaben aus der Musikdatei. Fehlt der Titel, steht dort der Dateiname |
| Quelldatei                                                  | Name der importierten Datei                                            |
| Spur                                                        | Name der Spur                                                          |
| Beginn, Ende                                                 | Zeitcode ab dem Startzeitcode des Projekts                             |
| Dauer                                                       | Minuten:Sekunden                                                       |

Die Angaben {{liest die App beim Import einer Audiodatei und beim AAF-Import aus der Datei,}{liest die App beim Import einer Audiodatei aus der Datei,}} zum Beispiel aus den ID3-Angaben einer MP3 oder den Angaben einer M4A-, AIFF- oder WAV-Datei. Sie bleiben an der Region, auch wenn die Datei im Projekt in ein anderes Format umgewandelt wurde. Spätere Änderungen an der Originaldatei erreichen das Projekt nicht.

{{Es entstehen `<Name>_music_report.csv` und `<Name>_music_report.pdf`. Die CSV-Datei verwendet Semikolons und öffnet sich in gängigen Tabellenprogrammen mit korrekten Umlauten. Das PDF im Querformat A4 nennt oben die Zahl der Musikstellen und ihre Gesamtdauer, zum Beispiel „Musikstellen: 4, zusammen 3:12“. }{Es entsteht `<Name>_music_report.csv`. Die Datei verwendet Semikolons und öffnet sich in gängigen Tabellenprogrammen mit korrekten Umlauten. Eine Fassung als PDF schreibt die Mac-App. }}Die Musikmeldung braucht kein gespeichertes Projekt. Bei einem Bereich ([Abschnitt 12.7](#k12-7)) enthält sie nur die Stellen im Bereich, auf den Bereich gekürzt. Enthält das Projekt keine Musik, wird keine Datei geschrieben, und die Meldung nach dem Export sagt das.

**Cart-Daten für die Sendeautomation:** Viele Sendeautomationen lesen Titel, Kennung und Sendezeitraum direkt aus der WAV-Datei (Cart Chunk nach AES46). Die Angaben tragen Sie unter **PROJEKT...** \> SENDEAUTOMATION (CART) ein ([Abschnitt 15.3](#k15-3)). Mit dem Haken stehen sie in der Datei der Mischung, nicht in den Stems. Marken mit einer Cart-Kennung ([Abschnitt 4.5](#k4-5)) gehen als Zeitmarken mit, höchstens acht. Die Meldung nach dem Export nennt sie.

### 12.9 Export-Warteschlange

Mit der Warteschlange legen Sie mehrere Exporte mit unterschiedlichen Einstellungen an und lassen sie nacheinander ausführen, {{zum Beispiel eine Mischung als WAV, eine als MP3 und ein MXF.}{zum Beispiel eine Mischung als WAV und eine als AAC.}}

1.  Im Export-Fenster die Einstellungen für den ersten Export wählen und **Zur Warteschlange** klicken. Das Fenster **Export-Warteschlange** öffnet sich, das Export-Fenster bleibt offen.
2.  Einstellungen für den nächsten Export ändern und wieder **Zur Warteschlange** klicken.
3.  Im Fenster **Export-Warteschlange** auf **Warteschlange starten** klicken.

Das Fenster öffnen Sie jederzeit über Datei \> **Export-Warteschlange...**. Jeder Auftrag zeigt Namen, Ausgaben und Zielordner sowie seinen Zustand: wartet, läuft, fertig, fertig mit Hinweisen, fehlgeschlagen oder abgebrochen. **Entfernen** löscht den gewählten Auftrag, **Erledigte entfernen** alle, die nicht mehr warten. Am Ende meldet die App „Export-Warteschlange fertig: ... erledigt, ... nicht erledigt.“

- Gespeichert werden die Einstellungen des Export-Fensters: Ausgaben und Formate, Name, Ziel, Normalisieren, Lautheitsumfang und ein gewählter Bereich. Gerechnet wird beim Abarbeiten jeweils mit dem aktuellen Stand des Projekts. Jeder Auftrag liefert dieselben Dateien wie derselbe Export über **EXPORT**.
- Steht **Ziel** auf „Bei jedem Export fragen“, verwendet ein Auftrag den zuletzt benutzten Exportordner. Es wird nicht nachgefragt.
- Ist der Zielordner eines Auftrags nicht erreichbar, wird der Auftrag mit „fehlgeschlagen: Ziel nicht erreichbar“ übersprungen, und die übrigen laufen weiter.

### 12.10 Region als Datei exportieren

{{Ein Rechtsklick auf eine Region und **Region als Datei exportieren...** speichert den Ton dieser Region als eigene Datei. Den Dateinamen und den Ordner wählen Sie im folgenden Dialog. Vorgeschlagen werden der Name der Region und der zuletzt benutzte Exportordner.}{Lange auf eine Region tippen und **Region als Datei exportieren...** wählen. Die App sichert den Ton dieser Region als eigene Datei. Den Ordner wählen Sie im folgenden Dialog, die Datei heißt wie die Region. Das geht auch ohne Abo.}}

- Exportiert wird der Ton, der in der Region zu hören ist, also innerhalb ihrer Grenzen in der Zeitleiste.
- Format: WAV 24 Bit in der Abtastrate der Region. Eine Mono-Region bleibt mono.
- Clip-Gain, Blenden und die Bearbeitung der Spur gehen nicht mit. Wer das Klangergebnis braucht, exportiert mit **Jede Spur einzeln** und einem Bereich ([Abschnitt 12.7](#k12-7)) oder nutzt Render in Place ([Abschnitt 12.11](#k12-11)).
- Die Datei trägt einen BWF-Zeitstempel mit der Position der Region in der Zeitleiste, ab dem Startzeitcode des Projekts.

### 12.11 Render in Place

{{Render in Place rechnet eine Spur samt Kanalzug und Inserts in eine neue Audiospur.}{Render in Place rechnet eine Spur samt Klangmodulen in eine neue Audiospur. Die Funktion gehört zum Abo ([Abschnitt 1.4](#k1-4)).}} So sparen Sie Rechenleistung oder halten einen Klangstand fest. Die Funktion gibt es nur im Manual-Modus.

1.  Rechtsklick auf den Spurkopf und **Render in Place...** wählen.
2.  Im Fenster **Render in Place** einstellen:
    - **Name der neuen Spur:** vorgegeben ist der Spurname mit der Endung `.rnd`.
    - **Rendern:** **Kanalzug und Inserts** oder **Spurausgang mit Fader und Pan**.
    - **Quellspur:** **Inaktiv schalten** (Grundeinstellung), **Stummschalten** oder **Behalten**.
3.  **Rendern** klicken.

Die neue Spur entsteht direkt unter der Quellspur. {{Sie hat keine Rolle, keine Inserts und keine Klangmodule,}{Sie hat keine Rolle und keine Klangmodule,}} denn der Klang steckt bereits in der Datei. Der Vorgang ist ein einziger Undo-Schritt.

| Rendern                       | Was gerechnet wird                             | Neue Spur                                                                                                         |
|-------------------------------|------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| Kanalzug und Inserts          | Signal vor dem Fader                           | Übernimmt Fader, Pan, Automation, Sends, Ausgang, VCA und Link der Quellspur und klingt dadurch wie diese        |
| Spurausgang mit Fader und Pan | Ausgang der Spur mit Fader, Pan und Automation | Fader auf 0 dB, Pan in der Mitte, keine Automation. Ausgang und Sends wie bei der Quellspur                       |

Haben Sie auf der Spur einen Zeitbereich ausgewählt ([Abschnitt 6.3](#k6-3)), wird nur dieser Bereich gerendert. Das Fenster nennt ihn, und die Zeile **Quellspur** heißt dann **Regionen im Bereich auf der Quellspur**: Nur die Regionen im Bereich werden inaktiv geschaltet bzw. stummgeschaltet.

Die Spur muss aktiv und hörbar sein, darf also nicht stumm sein, und Solo auf anderen Spuren muss aus sein. Wird eine Monospur durch ihren Kanalzug zu Stereo und steht ihr Pan nicht in der Mitte, rendern Sie den Spurausgang. Die App weist in diesem Fall darauf hin.

### 12.12 Lautheitsverlauf

Der Lautheitsverlauf zeigt als eigene Bahn „LAUTHEIT“ unter den Spuren und Bus-Bahnen, wie laut die gerenderte Mischung über die Zeit ist. Sie schalten ihn über Ansicht \> **Lautheitsverlauf** ein und aus, ab Werk ist er zu sehen. Die Einstellung bleibt über einen Neustart erhalten.

- Gemessen wird die Mischung, die der Export schreibt, nicht die laufende Abhöre. Vor dem ersten **AUTO MIX** oder Export und nach jeder Änderung, die die Mischung veraltet, ist die Bahn grau und zeigt „AUTO MIX oder Export misst die Mischung“.
- Die blaue Linie ist die Momentan-Lautheit (Momentary, 400 ms), die weiße die Kurzzeit-Lautheit (Short-Term, 3 s), gemessen alle 100 ms nach EBU R128.
- Links stehen die integrierte Lautheit des ganzen Programms und der Zielwert des Lautheitsprofils.
- Die grüne Linie zeigt den Zielwert, das grüne Band die Toleranz von 1 LU darüber und darunter. Die rote Linie liegt 5 LU über dem Ziel. Stellen, an denen die Kurzzeit-Lautheit darüber liegt, sind rot hinterlegt.

{{## 13 Fernvertonung, virtuelle Kamera und Cue

Bei der Fernvertonung sitzt der Sprecher an einem anderen Ort und ist über einen Browser- oder Konferenzdienst verbunden. Dafür bringt voyzSESSION PRO ein eigenes virtuelles Audiogerät und eine virtuelle Kamera mit. Der Sprecher sieht Ihr Bild, hört Video und Regie und spricht direkt in Ihre Aufnahmespur.

### 13.1 Einmalige Einrichtung

1.  **Audiotreiber installieren:** Einstellungen \> Audio/Video..., dort beim virtuellen Audiogerät auf **Installieren** klicken. Danach die App neu starten. Es entstehen zwei Geräte: voyzSESSION Send (Ausgang aus der App) und voyzSESSION Return (Eingang in die App). Wieder entfernen lässt er sich an derselben Stelle mit **Entfernen**.
2.  **Kamera installieren:** Im App-Menü **Virtuelle Kamera installieren...** wählen. Die App muss dazu im Ordner Programme liegen. macOS verlangt eine Freigabe unter Systemeinstellungen \> Allgemein \> Anmeldeobjekte & Erweiterungen \> Kameraerweiterungen. Unter Umständen ist ein Neustart nötig. **Virtuelle Kamera: Zustand...** zeigt an, ob die Kamera aktiv ist. Wieder entfernen: **Virtuelle Kamera entfernen...** im App-Menü.
3.  In den A/V-Einstellungen **Virtuelle Kamera (Video an Browser)** einschalten.


### 13.2 Eine Sitzung durchführen

1.  Im Konferenz- oder Browserdienst (zum Beispiel SessionLink PRO, Zoom oder Teams) einstellen: Mikrofon = voyzSESSION Send, Lautsprecher = voyzSESSION Return, Kamera = voyzSESSION.
2.  In voyzSESSION PRO die Sprecherspur auf den Eingang voyzSESSION Return L (oder R) legen.
3.  Im Mixer am Kanalzug **CUE** mit **MESSEN** die Laufzeit messen. Die App schickt einen leisen Testton zum Sprecher und sucht ihn im Rückweg. Das Ergebnis wird in Millisekunden angezeigt.
4.  Wie gewohnt aufnehmen ([Kapitel 4](#k4)).
5.  **Nach der Aufnahme:** Rechtsklick auf den Take \> **Um Laufzeit ausrichten**. Der Take wird um die gemessene Verzögerung nach vorn verschoben und liegt danach wieder synchron zum Bild.

### 13.3 Cue: Was der Sprecher hört

Der Cue-Weg zum Sprecher enthält den Ton von Video und Zuspielspuren, die bisherigen Takes und die Rückansage (Talkback). Die eigene Live-Stimme wird nicht zurückgeschickt, damit der Sprecher sich nicht verzögert hört.

- **TALK** im Kanalzug **CUE** schaltet das Talkback-Mikrofon zu, nur im Stillstand. Talkback ist nie auf den eigenen Lautsprechern zu hören.
- Der Cue-Fader regelt die Lautstärke zum Sprecher (-48 bis +6 dB). Gesendet wird mit -23 LUFS.
- Bei normaler Wiedergabe ist der Rückweg nur zu hören, wenn auf der Spur die Taste I (Eingang abhören) aktiv ist. Während der Aufnahme ist er immer hörbar.

### 13.4 Kabinenfenster und Videofenster

Für einen Sprecher in der eigenen Kabine gibt es das Kabinenfenster (Fenster \> Kabinenfenster, Cmd+Shift+B). Es wird über einen per HDMI angeschlossenen Monitor angezeigt und ist damit verzögerungsfrei. Links steht der Prompter, rechts das Bild mit Timecode, während der Aufnahme erscheint ein roter Rahmen. Das Videofenster (Fenster \> Videofenster, Cmd+9) zeigt nur das Video ohne Rahmen. Unter Fenster \> Video auf wählen Sie, wo es erscheint (automatisch, auf einem externen Bildschirm oder als Fenster), und blenden den Timecode ein. Das Bild oder die Kabinenansicht lässt sich auch über ein Videogerät ausgeben ([Abschnitt 13.5](#k13-5)).

### 13.5 Bild auf einem Videogerät ausgeben

voyzSESSION PRO kann das Bild über ein Videogerät von Blackmagic Design ausgeben, zum Beispiel an einen Kontrollmonitor oder an den Monitor in der Sprecherkabine. Geprüft ist die Ausgabe mit dem UltraStudio Express Monitor 3G. Der Ton läuft weiter über Ihr Interface.

**Einrichten**

1.  Laden Sie „Desktop Video“ in Version 16 oder neuer von der Support-Seite von Blackmagic Design und installieren Sie es. Prüfen Sie dabei, welche macOS-Version der Treiber verlangt: Das kann eine neuere sein als für voyzSESSION PRO.
2.  macOS fragt danach nach neuen Erweiterungen. Öffnen Sie Systemeinstellungen \> Allgemein \> Anmeldeobjekte & Erweiterungen, wählen Sie unter „Erweiterungen“ den Reiter „Nach Kategorie“ und schalten Sie die Einträge von Blackmagic ein. Es sind mehrere, und der nächste erscheint unter Umständen erst, wenn der vorige eingeschaltet ist.
3.  Schließen Sie das Gerät mit einem Thunderbolt-Kabel an. Ein einfaches USB-C-Ladekabel passt in die Buchse, reicht aber nicht: Die App findet das Gerät dann nicht.

**Einschalten:** Öffnen Sie Einstellungen \> Audio/Video... und wählen Sie im Abschnitt **VIDEOHARDWARE** unter **INHALT**, was das Gerät ausgibt. Dieselbe Auswahl steht im Menü unter Fenster \> Video auf \> Videohardware.

- **Nur Bild:** das Video bildfüllend, ohne Einblendungen. Im Vorlauf läuft der Streamer mit, wenn er eingeschaltet ist ([Abschnitt 4.2](#k4-2)).
- **Bild und Timecode:** das Video groß, darunter ein Streifen mit dem Timecode. Er wird im Vorlauf und während der Aufnahme rot.
- **Kabine (Prompter, Bild, Timecode):** die Ansicht des Kabinenfensters, links der Prompter, rechts das Bild mit Timecode, während der Aufnahme mit rotem Rahmen.
- **FORMAT:** das Format, das Ihr Monitor annimmt. 1080p50 passt für Material mit 25 und mit 50 Bildern je Sekunde. Wählen Sie bei Material mit 23,976 oder 24 Bildern das Format mit derselben Bildrate, sonst wiederholen sich Bilder ungleichmäßig.
- **BILDVERSATZ:** Viele Monitore zeigen das Bild verzögert. Wählen Sie einen Wert mit dem Zusatz „früher“, bis Bild und Ton zusammenpassen.

Die Einstellungen gelten für den Mac, nicht für das Projekt, und bleiben nach einem Neustart erhalten. Ziehen Sie das Gerät ab, arbeitet die App weiter; stecken Sie es wieder an, kommt das Bild zurück.

**Der Eintrag ist grau:** Der Grund steht dabei. Entweder fehlt der Treiber, er ist zu alt (nötig ist Desktop Video 16 oder neuer), oder es ist kein Gerät angeschlossen. Meldet die App „Ein anderes Programm benutzt das Videogerät.“, beenden Sie dort die Videoausgabe.

}{}}{{## 14 Externe Steuerung: Stream Deck, Bedienpulte, OSC

voyzSESSION PRO lässt sich mit einem Elgato Stream Deck, einem Mackie-Control-Pult oder per OSC steuern. Das ist zum Beispiel nützlich, wenn ein Sprecher allein in der Kabine arbeitet.

### 14.1 Stream Deck

1.  Im App-Menü **Stream Deck: Plugin installieren...** wählen. Die Elgato-Software übernimmt das Plugin.
2.  Unter **Stream Deck: Belegung laden** die passende Vorlage wählen: Stream Deck (15 Tasten), Stream Deck MK.2 (15 Tasten), Stream Deck Mini (6 Tasten), Stream Deck XL (32 Tasten) oder Stream Deck + (Regler).
3.  In den A/V-Einstellungen **OSC-Fernsteuerung** einschalten. Das Plugin kommuniziert über OSC mit der App.

Die Tasten zeigen den Zustand der App an, etwa ein/aus oder aktuelle Werte. Die Kanalzug-Tasten stehen in derselben Reihenfolge wie im Mixer und schalten auch Zuspielspuren.

### 14.2 Mackie-Control-Pult (MCU)

Wählen Sie in den A/V-Einstellungen unter **MCU-FADERSTEUERUNG (MIDI)** den MIDI-Anschluss Ihres Pults. Der Zusatz **EMPFÄNGT** zeigt an, dass Daten vom Pult ankommen.

| Bedienelement am Pult           | Funktion                                              |
|---------------------------------|-------------------------------------------------------|
| 8 Fader (berührungsempfindlich) | Lautstärke der Züge, wie der Fader auf dem Bildschirm |
| V-Pot, V-Pot drücken            | Pan, Pan auf Mitte                                    |
| REC, SOLO, MUTE, SELECT         | Je Kanal (REC nur auf Spuren, nicht auf Bussen)                 |
| PLAY, STOP, RECORD              | Transport (STOP im Stillstand springt zum Anfang)     |
| CYCLE                           | Loop                                                  |
| Rückspulen, Vorspulen           | Spulen                                                |
| BANK, CHANNEL                   | Fader-Bank um 8 bzw. 1 Zug verschieben                |

Die Fader-Bank enthält zuerst die Spuren, dann Ihre Gruppen und AUX-Busse, die VCA-Fader, die Gruppen VOICE und IT, sofern vorhanden, und zuletzt den Master. Die Timecode-Anzeige des Pults läuft mit.

### 14.3 OSC und Anzeigen im Browser

- **OSC:** Mit **OSC-Fernsteuerung** empfängt die App auf Port 8000. In der Grundeinstellung nimmt sie nur Befehle von Programmen auf demselben Rechner an, etwa vom Stream Deck. Für ein Bedienpult oder Skript auf einem anderen Rechner schalten Sie **OSC von anderen Rechnern annehmen** ein. Dann kann jedes Gerät im Netzwerk die App steuern, denn OSC hat kein Passwort. Der Schalter wirkt sofort und ist nur bei eingeschalteter OSC-Fernsteuerung bedienbar. War OSC vor dem Update auf Version 2.1 bereits eingeschaltet, bleibt der Empfang aus dem Netzwerk eingeschaltet.
- **Rückmeldungen:** Die App meldet Zustände zurück, in der Grundeinstellung an 127.0.0.1:9000 (änderbar unter **OSC-ANTWORT AN**, zum Beispiel `192.168.1.42:9000` für einen anderen Rechner).
- Über OSC sind Transport, Spurfunktionen (Arm, Solo, Mute, Automationsmodus, Polarität), Schnitt, Marken, Ansichten, Mono und Dim der Abhöre, **AUTO MIX**, Speichern, Export und Talkback erreichbar. Ein Export über OSC liefert immer das ganze Projekt ([Abschnitt 12.7](#k12-7)). An einer OSC-Konsole mit Fader-Bank liegen die VCA-Fader hinter den AUX-Bussen, mit Fader, Mute, Solo und Name.
- **Konsolen-Anzeigen im Browser:** **Konsolen-Anzeigen (Web)** einschalten, mit **URLS KOPIEREN** die Adressen kopieren und auf einem Tablet oder zweiten Rechner im selben Netzwerk öffnen (Port 8422, mit Zugangsschlüssel in der Adresse). Die Verbindung ist unverschlüsselt: Wer den Netzwerkverkehr mitliest, sieht den Zugangsschlüssel und kann die Anzeigen ebenfalls öffnen. Projekt und Mischung lassen sich darüber nicht verändern, nur ansehen; die Touch-Kachel kann zusätzlich die Ansicht der Zeitleiste verschieben und zoomen.

}{}}## 15 Einstellungen, Projekte, Speichern und Wiederherstellen

### 15.1 Einstellungen > Allgemein{{ (Cmd+,)}{}}

| Zeile                | Funktion                                                                                                                                         |
|----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| Sprache              | Automatisch (Systemsprache), Deutsch, English, Français, Español, Italiano, Português. Die Änderung wirkt beim nächsten Start.                   |
| Lesesprache Prompter | Sprache, in der die Spracherkennung dem Text folgt                                                                                               |
| Pegel-Check          | „Pegel-Check beim Start zeigen“ ein oder aus. In der Grundeinstellung aus.                                                                      |
| Transkription        | „Aufnahmen automatisch transkribieren“ ein oder aus. {{In der Grundeinstellung aus: Dann}{Braucht das Sprachmodell. In der Grundeinstellung aus: Dann}} transkribiert die App, sobald der Skript-Editor eingeblendet ist oder eine Funktion den Text braucht ([Abschnitt 5.2](#k5-2)). |
| Sprache der Transkription | **Automatisch (erkennen)** oder eine feste Sprache. Gilt für Aufnahmen, die danach transkribiert werden. |
| Hinweise             | „Hinweise wieder anzeigen“ blendet einmalige Hinweise erneut ein                                                                                 |
| Projekt-Backups      | Wie viele frühere Fassungen der Projektdatei aufbewahrt werden: Aus, 3, 5, 10, 20 oder 50. In der Grundeinstellung 10 ([Abschnitt 15.4](#k15-4)) |

Direkt im Menü Einstellungen liegt der Schalter **Crossfade bei Überlappung** (in der Grundeinstellung eingeschaltet, siehe [Kapitel 6](#k6)).

### 15.2 Einstellungen > Audio/Video (Knopf A/V...)

Das Fenster ist in die Gruppen {{**AUDIOGERÄT**, **VIDEOHARDWARE**, **ROUTING**, **MONITORING UND AUFNAHME** und **STEUERUNG** gegliedert.}{**AUDIOGERÄT**, **ROUTING** und **MONITORING UND AUFNAHME** gegliedert.}}

{{- **AUSGANG und EINGANG:** Ausgabe- und Eingabegerät, unabhängig voneinander wählbar, zum Beispiel ein USB-Mikrofon zusammen mit einem Interface.
}{- **AUSGANG und EINGANG:** Das Gerät bestimmt iPadOS. Ein angeschlossenes Interface, USB-Mikrofon oder ein Kopfhörer wird von selbst benutzt.
}}- **ABTASTRATE und PUFFERGRÖSSE:** Puffergröße von 32 bis 1024 Samples. Ein kleiner Puffer verkürzt die Verzögerung im Kopfhörer, erhöht aber die Rechenlast. Darunter steht die gemessene Gesamtverzögerung („Roundtrip ... ms“).
{{- **VIDEOHARDWARE:** Bildausgabe über ein Videogerät von Blackmagic Design, mit **GERÄT**, **INHALT**, **FORMAT** und **BILDVERSATZ** ([Abschnitt 13.5](#k13-5)). Fehlt der Treiber, steht hier nur der Hinweis darauf.
}{}}- **Direktes Hardware-Monitoring (Software-Monitor stumm):** eingeschaltet lassen, wenn Sie sich über das Interface abhören (Grundeinstellung). Die Software-Abhöre ist dann stumm, damit Sie sich nicht doppelt hören.
- **AUFNAHMEVERZÖGERUNG:** verschiebt neue Takes um einige Samples, falls das Interface sie versetzt aufzeichnet.
{{- **Low-Latency-Monitoring - auf scharfen / abgehörten Spuren:** verkürzt die Verzögerung beim Abhören während der Aufnahme. Auf scharf geschalteten und abgehörten Spuren werden Plugins umgangen, sobald ihre Verzögerung zusammen den Wert **Grenze** übersteigt (0 bis 30 ms, Grundeinstellung 5 ms). Diese Plugins werden orange markiert. Außerdem fallen diese Spuren aus dem Latenzausgleich der Gruppen und AUX-Busse, damit ihr Eingang ohne zusätzliche Verzögerung zu hören ist. Der Export ist davon nicht betroffen. Nach jedem Start ist der Schalter aus. Den Wert **Grenze** merkt sich die App.
- **Außerdem:** MCU-Pult, virtuelles Audiogerät, Konsolen-Anzeigen im Browser, OSC und virtuelle Kamera ([Kapitel 13](#k13) und 14).

}{- **Low-Latency-Monitoring - auf scharfen / abgehörten Spuren:** verkürzt die Verzögerung beim Abhören während der Aufnahme. Scharf geschaltete und abgehörte Spuren fallen dann aus dem Latenzausgleich der Gruppen und AUX-Busse. Der Export ist davon nicht betroffen. Nach jedem Start ist der Schalter aus.

}}### 15.3 Projekteinstellungen (Knopf PROJEKT...)

Änderungen wirken sofort.

- **AUDIO, Abtastrate:** Die Abtastrate wird vom Projekt bestimmt, nicht vom Interface. Bei einem leeren Projekt stellen Sie sie direkt ein. Enthält das Projekt bereits Material, wählen Sie **Kopie mit anderer Abtastrate speichern**. Die App rechnet dann eine Kopie um, das Original bleibt unverändert.
- **ZEIT UND BILD:** Bildrate (23,976 bis 60 fps, auch Drop-Frame), Startzeitcode (Schnellwahl 00:00:00:00 oder 10:00:00:00) und **Vom Video übernehmen**. Weicht die Bildrate des Videos ab, wird sie rot angezeigt.
- **LAUTHEIT:** Lautheitsprofil und Mischart ([Abschnitt 7.1](#k7-1)).
- **FOLGE:** Angaben für Podcasts ([Abschnitt 12.5](#k12-5)).
- **SENDEAUTOMATION (CART):** Cut-ID, Kategorie, Klassifikation, Kunden-ID, Letzte Worte, Webadresse und Sendezeitraum. Ohne Datum gilt der Beitrag ab sofort und ohne Ablauf. Titel, Autor und Kommentar kommen aus der Folge. Die Angaben stehen nur mit dem Haken **Cart-Daten** im Export in der Datei ([Abschnitt 12.8](#k12-8)).

### 15.4 Speichern, Vorlagen, Wiederherstellen

- {{Speichern mit Cmd+S, Speichern unter mit Cmd+Shift+S oder über den Knopf **DATEI**. Ein Projekt ist ein Ordner mit der Endung `.voyz`.}{Speichern und Speichern unter finden Sie im Menü **DATEI**. Ein Projekt hat die Endung `.voyz` und liegt im Ordner `Projects` der App. In der App Dateien finden Sie ihn unter **Auf meinem iPad** \> **voyzSESSION**. Projekte, die Sie dort hineinlegen, erscheinen unter **DATEI** \> **Projekt öffnen...**.}} Projekte aus Versionen bis 2.2.0 enden auf `.satkproj`; die App öffnet sie weiter und behält ihre Endung beim Speichern. Diese älteren Versionen können `.voyz` nicht öffnen. Aufnahmen werden direkt im Unterordner `audio` des gespeicherten Projekts abgelegt. Ein neues Projekt sollte deshalb vor der ersten Aufnahme gespeichert werden. Das Projekt merkt sich auch die Position des Abspielkopfs; beim nächsten Öffnen steht er wieder dort.
- **Projekt-Backups:** Bei jedem Speichern legt die App die bisher gespeicherte Projektdatei im Unterordner `Backups` des Projekts ab. Das ist nur die Projektdatei, ohne Ton. Wie viele Backups bleiben, stellen Sie unter Einstellungen \> **Allgemein...** ein (Grundeinstellung 10). Ist die Zahl erreicht, fällt das älteste Backup weg.
- **Zurück zu einer früheren Fassung:** Im Knopf **DATEI** öffnet **Zurück zur gespeicherten Fassung** das Projekt so, wie es zuletzt gespeichert wurde. Alle Änderungen seit dem letzten Speichern gehen dabei verloren, und das lässt sich nicht rückgängig machen. Unter **Zurück zu Backup** stehen die Backups mit Datum und Uhrzeit, das neueste zuerst. Das gewählte Backup wird geöffnet, das gespeicherte Projekt bleibt unverändert, bis Sie speichern. Danach wird es selbst zum Backup. Beide Befehle fragen vorher nach und sind nur bei einem gespeicherten Projekt verfügbar.
{{- Cmd+S während eines **AUTO MIX** wird vorgemerkt und danach ausgeführt.}{- Speichern während eines **AUTO MIX** wird vorgemerkt und danach ausgeführt.}}
- **Vorlagen:** **DATEI** \> **Aktuelles als Vorlage speichern...** {{speichert Spuren, Einstellungen, Inserts, Profil und Prompter-Text}{speichert Spuren, Einstellungen, Profil und Prompter-Text}}, aber keine Aufnahmen, kein Video, keine Kapitel und keine Marken. Von Hand eingestellte Werte der Klangmodule gehen mit, auch die des EQ. Was der AUTO MIX aus dem Ton berechnet hat, bleibt draußen, ebenso Wiedergabetempo und Shuffle. Neue Projekte legen Sie dann mit **DATEI** \> **Neu aus Vorlage** an. Zuspielspuren behalten in der Vorlage ihre Rolle und ihre Zuordnung zu den Tonspuren des Videos. Beim nächsten Videoimport füllt die App diese Spuren ([Abschnitt 3.4](#k3-4)). Auch das Exportziel wird in der Vorlage gespeichert.{{}{ Eine eigene Vorlage entfernen Sie mit **DATEI** \> **Vorlage löschen**.}}
- **Automatische Sicherung:** Die App speichert bei Änderungen alle 30 Sekunden einen Wiederherstellungsstand. Nach einem Absturz bietet sie ihn beim nächsten Start an. **Wiederherstellen** öffnet diesen Stand, {{**Verwerfen** legt ihn in den Papierkorb. **Später** oder Esc lässt ihn liegen,}{**Verwerfen** löscht ihn. **Später** lässt ihn liegen,}} und die App fragt beim nächsten Start erneut. Liegen mehrere Stände vor, zeigt ein Fenster alle mit Projektname und Uhrzeit, der neueste ist ausgewählt.
- **Unterbrochene Aufnahme:** Wurde eine laufende Aufnahme durch einen Absturz unterbrochen, meldet die App beim nächsten Öffnen „Unterbrochene Aufnahme gefunden“. **Wiederherstellen** legt sie als Take an, {{**Verwerfen** legt die Dateien in den Papierkorb. **Später**, Esc oder das Schließen des Fensters lassen sie unverändert liegen,}{**Verwerfen** entfernt die Dateien. **Später** oder das Schließen des Fensters lässt sie unverändert liegen,}} und die App fragt beim nächsten Öffnen erneut.
{{- **Beenden:** Bei ungespeicherten Änderungen fragt die App, ob gespeichert, verworfen oder abgebrochen werden soll. Dieselbe Frage erscheint bei Neu und Öffnen.}{- **App verlassen:** Wechseln Sie zu einer anderen App, sichert voyzSESSION PRO den Stand von selbst. Auch wenn iPadOS die App inzwischen beendet hat, öffnet sie beim nächsten Start dasselbe Projekt, samt ungespeicherter Änderungen. Aufnahme und Wiedergabe laufen im Hintergrund weiter. Bei Neu und Öffnen fragt die App, ob ungespeicherte Änderungen gespeichert oder verworfen werden sollen.}}
- **Sessions:** {{Das Feld mit dem Projektnamen in der Kopfleiste öffnet die Liste Ihrer Sessions.}{Das Listensymbol in der Kopfleiste öffnet die Liste Ihrer Sessions.}} Jedes geöffnete Projekt kommt von selbst dazu, bis zu 100 Projekte. Ein Klick auf ein anderes Projekt speichert das offene und wechselt{{; mit Ctrl+Tab und Ctrl+Umschalt+Tab geht es zur nächsten und vorherigen Session.}{.}} Neben jedem Projekt steht, ob es exportiert, seit dem Export geändert oder noch nicht exportiert ist. **Projekt zu Sessions hinzufügen...** nimmt ein Projekt auf, **Aus Sessions entfernen** nimmt es nur aus der Liste, die Dateien bleiben.

{{}{### 15.9 An den Mac übergeben

Ein Projekt vom iPad lässt sich in voyzSESSION PRO auf dem Mac weiterbearbeiten, mit allen Spuren, Schnitten und Einstellungen. Die Übergabe braucht kein Abo auf dem iPad.

1.  Wählen Sie **DATEI** \> **An den Mac übergeben...**. Die App speichert das Projekt und öffnet das Teilen-Fenster.
2.  Wählen Sie den Weg, zum Beispiel AirDrop oder **In Dateien sichern** (iCloud Drive, USB-Stick).
3.  Öffnen Sie das Projekt auf dem Mac in voyzSESSION PRO.

Enthält das Projekt ein Video, geht es als zweite Datei mit. Lassen Sie Projekt und Video auf dem Mac im selben Ordner, dann findet die App das Video. Das Projekt auf dem iPad bleibt, wie es ist.

Auf dem Mac muss eine aktuelle Fassung von voyzSESSION PRO installiert sein.

}}### 15.5 Einstellungen > Tastaturbefehle (Alt+K)

Unter Einstellungen \> **Tastaturbefehle...** belegen Sie die Tasten der App nach Ihren Wünschen. Das Fenster **Tastaturbefehle** listet die Befehle nach Bereichen geordnet, zum Beispiel Transport, Bearbeiten, Datei und Ansicht. Neben jedem Befehl stehen seine Tasten.

- **Taste hinzufügen:** auf das Pluszeichen neben dem Befehl klicken und die gewünschte Taste bzw. Tastenkombination drücken.
- **Taste ändern oder entfernen:** auf die Taste klicken und **Diese Taste ändern** oder **Diese Taste entfernen** wählen.
- **Konflikte:** Ist die Taste schon einem anderen Befehl zugewiesen, fragt die App, ob sie stattdessen dem neuen Befehl zugewiesen werden soll (**Neu zuweisen**).
- **Werkseinstellung** setzt nach einer Rückfrage alle Tasten auf die Grundbelegung zurück ([Anhang A](#anhang-a)).

Die Belegung wird sofort gespeichert und gilt für alle Projekte. Eine Taste, die Sie einem Befehl wegnehmen, löst diesen Befehl nicht mehr aus.

## Anhang

### A Tastenkombinationen

{{Die Tabelle zeigt die Werkseinstellung.}{Die Tasten gelten mit angeschlossener Tastatur. Die Tabelle zeigt die Werkseinstellung.}} Unter Einstellungen \> **Tastaturbefehle...** (Alt+K) können Sie die Tasten ändern ([Abschnitt 15.5](#k15-5)). Tasten ohne Cmd, Alt oder Control wirken nicht, solange ein Textfeld aktiv ist.

| Bereich    | Taste                             | Funktion                                                     |
|------------|-----------------------------------|--------------------------------------------------------------|
| Transport  | Leertaste                         | Wiedergabe, Stopp                                            |
| Transport  | Alt+Leertaste | Schnitt vorhören ([Abschnitt 6.15](#k6-15)) |
| Transport  | R                                 | Aufnahme starten oder beenden                                |
| Transport  | L                                 | Loop ein oder aus                                            |
| Transport  | Return, Ende, Pos1                | Zum Anfang, zum Ende, auf Position 0                         |
| Transport  | Komma, Punkt                      | 1 Sekunde zurück oder vor                                    |
| Marken     | Alt+M                             | Marke setzen                                                 |
| Marken | Cmd+Shift+Return | Kapitel am Abspielkopf setzen |
| Marken     | 1 bis 9, Shift+1 bis 9            | Marke setzen, Marke anspringen                               |
| Marken     | Alt+Komma, Alt+Punkt              | Vorige oder nächste Marke                                    |
| Bearbeiten | Cmd+Z, Cmd+Shift+Z                | Widerrufen, Wiederholen                                      |
| Bearbeiten | Cmd+E                             | Teilen                                                       |
| Bearbeiten | Cmd+G, Cmd+Shift+G | Regionen gruppieren, Gruppe auflösen |
| Bearbeiten | Cmd+X                             | Ausschneiden                                                 |
| Bearbeiten | Cmd+C, Cmd+V, Cmd+D               | Kopieren, Einfügen, Duplizieren                              |
| Bearbeiten | Cmd+A                             | Alle Takes auswählen                                         |
| Bearbeiten | Entf oder Rücktaste               | Auswahl löschen (Zeitbereich, Takes oder ausgewählte Spuren) |
| Bearbeiten | M                                 | Take stummschalten                                           |
| Bearbeiten | S                                 | AutoCut                                                      |
| Bearbeiten | Q, W | Anfang bis zum Abspielkopf kürzen, Ende ab dem Abspielkopf kürzen |
| Bearbeiten | Cmd+Alt+1 bis 9 | Auswahl in Ablage 1 bis 9 legen ([Abschnitt 6.11](#k6-11)) |
| Bearbeiten | F                                 | Blende oder Crossfade                                        |
| Bearbeiten | I                                 | Audio am Abspielkopf importieren                     |
| Bearbeiten | Cmd+Pfeil nach oben/unten         | Take auf Nachbarspur verschieben, mit Shift kopieren         |
| Bearbeiten | Pfeil links/rechts                | Auswahl um 1 Bild verschieben, mit Shift um 1 Sekunde        |
| Ansicht    | Cmd+=, Cmd+Minus                  | Zoom                                                         |
| Ansicht    | 0, Z                              | Ganzes Projekt, Auswahl                                      |
| Ansicht    | Control+Alt+Pfeil nach oben/unten | Spurhöhe                                                     |
| Ansicht    | Cmd+1, Cmd+2, Cmd+3               | Video, Prompter, Skript-Editor ein/aus                       |
| Ansicht    | Cmd+Alt+Pfeil nach oben/unten     | Höhe der Wellenform                                          |
| Mischen    | Cmd+M                             | AUTO MIX                                                     |
| Projekt | Cmd+N, Cmd+O | Neues leeres Projekt, Projekt öffnen |
| Projekt    | Cmd+S, Cmd+Shift+S                | Speichern, Speichern unter                                   |
| Fenster    | Cmd+,                             | Einstellungen \> Allgemein                                   |
| Fenster    | Alt+K                             | Einstellungen \> Tastaturbefehle                             |
{{| Fenster    | Cmd+9                             | Videofenster                                                 |
| Fenster    | Cmd+Shift+B                       | Kabinenfenster                                               |
}{}}| Fenster    | Cmd+Shift+K                       | Kapitel                                                      |
| Prompter   | Cmd+Plus, Cmd+Minus, Cmd+0        | Schriftgröße                                                 |
| Hilfe      | Cmd+Shift+/                       | Benutzerhandbuch                                             |

### B Glossar

| Begriff                         | Bedeutung                                                                            |
|---------------------------------|--------------------------------------------------------------------------------------|
| AUTO MIX                        | Automatische Mischung im Assist-Modus                                                |
| AUX-Bus                         | Sammelkanal, der über Sends gespeist wird, zum Beispiel für einen gemeinsamen Hall |
| Bounce                          | Die Mischung so in eine Datei schreiben, wie sie zu hören ist                        |
| Clip-Gain                       | Lautstärke direkt am Take, vor dem Kanalzug                                          |
| Crossfade                       | Überblendung zwischen zwei Takes                                                     |
| Ducking                         | Automatisches Absenken von Musik oder Atmo, während gesprochen wird                  |
| Fader                           | Schieberegler für die Lautstärke                                                     |
| Gruppe                          | Sammelkanal, in den Spuren über ihren Ausgang laufen, zum Beispiel VOICE und IT |
{{| Insert                          | Platz für ein Plugin im Kanalzug                                                     |
}{}}| IT (Internationaler Ton)        | Alle Bestandteile außer dem Sprecher: O-Ton, Musik, Atmo, Effekte                    |
| Link                            | Verbindung von Spuren, deren Fader, Mute, Solo und Aufnahmebereitschaft gemeinsam reagieren |
| LRA                             | Lautheitsumfang, also wie stark die Lautheit über das Programm schwankt             |
| LUFS, LU                        | Maßeinheiten für die wahrgenommene Lautheit. -23 LUFS ist die Fernsehnorm in Europa. |
| O-Ton                           | Originalton aus dem Video, zum Beispiel ein Interview                                |
| Polarität                       | Ausrichtung der Schwingung. Gedreht hebt sie sich mit dem Original auf. |
| Pre-Fader, Post-Fader           | Abgriff eines Sends vor oder hinter dem Fader |
| Pre-Roll, Post-Roll             | Vorlauf und Nachlauf einer Aufnahme                                                  |
| Punch                           | Aufnahme nur in einem festgelegten Bereich, um eine Stelle zu ersetzen               |
| Reconform                       | Anpassen des Projekts an einen geänderten Bildschnitt |
| Rolle                           | Art des Inhalts einer Spur (Sprecher, Musik usw.), steuert die Automatik             |
| Scharf schalten                 | Eine Spur für die Aufnahme vorbereiten                                               |
| Send                            | Abzweig eines Signals auf einen AUX-Bus, zusätzlich zum Ausgang |
| Sidechain                       | Fremdes Signal, {{auf das ein Plugin oder EQ-Band reagiert}{auf das ein EQ-Band reagiert}} |
| Stem                            | Einzelner Bestandteil der Mischung als eigene Datei, zum Beispiel nur die Stimme     |
| Sync-Punkt                      | Markierte Stelle in einem Take, die beim Verschieben und beim Platzieren per Spot maßgeblich ist |
| Take, Region                    | Aufgenommenes oder importiertes Stück Audio auf einer Spur                           |
| Regionen-Gruppe | Regionen, die zusammen ausgewählt und bearbeitet werden{{ (Cmd+G)}{}} |
| True Peak (dBTP)                | Tatsächlicher höchster Spitzenwert des Signals                                       |
| VCA                             | Fader ohne eigenes Audio, der die Lautstärke seiner Mitglieder gemeinsam verändert |

### C Fehlerbehebung

| Problem                                               | Lösung                                                                                                                                                                         |
|-------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Pegel-Check zeigt „Kein Signal“                       | {{Mikrofon im Pegel-Check und unter A/V... \> EINGANG prüfen. Außerdem prüfen, ob macOS den Mikrofonzugriff erlaubt (Systemeinstellungen \> Datenschutz & Sicherheit \> Mikrofon).}{Anschluss des Mikrofons und den Eingang im Spurkopf prüfen. Außerdem prüfen, ob iPadOS den Mikrofonzugriff erlaubt (Einstellungen \> Datenschutz & Sicherheit \> Mikrofon).}} |
| REC startet keine Aufnahme                            | Eine Spur muss scharf geschaltet sein (R). Ohne scharfe Spur meldet die App „Keine Spur scharf“. Ein neues Projekt muss zuerst gespeichert werden.                             |
| Die eigene Stimme ist doppelt oder hallig zu hören    | Die Stimme kommt über Interface und Software gleichzeitig. Unter A/V... Direktes Hardware-Monitoring einschalten oder am Interface den Direct Monitor ausschalten.               |
| AUTO MIX startet nicht                                | Solo ausschalten, laufende Aufnahme beenden, in den Assist-Modus wechseln. Mindestens ein Take muss vorhanden sein.                                                            |
| AUTO MIX leuchtet blau                                | Die gespeicherte Mischung passt nicht mehr zum Projekt. AUTO MIX erneut ausführen.                                                                                             |
| Meldung, dass der Export übersteuern würde (Manual-Modus) | Master-Fader herunterziehen oder beim Export „Normalisieren“ aktivieren.                                                                                                       |
{{| Ein Plugin fehlt in der Liste                         | Im Slot-Menü Plugins neu suchen... wählen. Instrumente werden grundsätzlich nicht angeboten.                                                                                            |
| Ein Plugin bringt die App zum Absturz                 | Das Plugin kommt beim nächsten Start auf die Sperrliste. Nach einem Update des Plugins neu scannen.                                                                            |
}{}}| Der Prompter folgt der Stimme nicht                   | {{Spracherkennung in macOS erlauben und die Diktierfunktion einschalten.}{Spracherkennung erlauben (Einstellungen \> Datenschutz & Sicherheit \> Spracherkennung) und die Diktierfunktion einschalten.}} Mit LANG die Sprache des Textes einstellen.                                                             |
| Der Skript-Editor bleibt leer                         | Rolle der Spur prüfen: Nur Sprecher- und O-Ton-Spuren bekommen Text. Eine importierte Datei hat oft „Keine Rolle“, dann **O-Ton** wählen. Danach Transkribieren drücken, falls der Knopf erscheint ([Abschnitt 5.2](#k5-2)).                                                                                                              |
{{| Die virtuelle Kamera erscheint nicht                  | Die App muss im Ordner Programme liegen. Erweiterung in den Systemeinstellungen freigeben, gegebenenfalls den Mac neu starten und die Kamera unter A/V... einschalten.         |
| voyzSESSION Send oder Return fehlt                    | Treiber unter A/V... installieren und die App neu starten.                                                                                                                     |
| Videohardware ist grau oder zeigt kein Bild | Der Grund steht dabei: Desktop Video (Version 16 oder neuer) installieren oder aktualisieren, seine Erweiterungen in den Systemeinstellungen einschalten, Gerät mit einem Thunderbolt-Kabel anschließen. Benutzt ein anderes Programm das Gerät, dort die Videoausgabe beenden ([Abschnitt 13.5](#k13-5)). |
}{| Das Sprachmodell lässt sich nicht laden | Internetverbindung prüfen. Auf dem iPad müssen etwa 720 MB frei sein. Dann erneut auf Transkribieren tippen. |
| Ein Abo wird nicht erkannt | Einstellungen \> Abo... öffnen und Käufe wiederherstellen antippen. Das iPad muss mit dem Apple-Account angemeldet sein, der das Abo gekauft hat. |
}}| Die Bildrate wird rot angezeigt                       | Video und Projekt haben unterschiedliche Bildraten. Unter PROJEKT... „Vom Video übernehmen“ wählen.                                                                            |
| Export bricht ab: Ziel nicht erreichbar               | {{Server-Laufwerk verbinden oder im Export-Fenster unter Ziel einen anderen Ordner wählen.}{Im Export-Fenster unter Ziel den Ordner neu wählen oder „Bei jedem Export fragen“ einstellen.}} |
{{| AAF-Import: Mediendateien nicht gefunden              | **Ordner wählen ...** klicken und den Ordner mit den Medien des Schnitts angeben. Die App sucht auch in Unterordnern. |
}{}}| Ein Take lässt sich nicht verschieben | Seine Position ist gesperrt (Schloss vor dem Namen). Per Rechtsklick Position sperren abschalten. |
| Zeit einfügen oder Löschen und nachrücken tut nichts | Zuerst einen Zeitbereich über die Spuren ziehen. Meldet die App gesperrte Regionen, deren Sperre aufheben. |
| Einfügen fügt nicht alles ein | Unter der Zielspur fehlen Spuren für mehrspurigen Inhalt. Spuren anlegen oder weiter oben einfügen. |
| Zur Originalzeit verschieben fehlt oder ist grau | Die Datei hat keinen BWF-Zeitstempel, oder der Zeitstempel liegt vor dem Startzeitcode des Projekts. Startzeitcode unter PROJEKT... prüfen. |
| Reconform: Zeiten passen nicht zum Startzeitcode | Startzeitcode und Bildrate unter PROJEKT... an die Sequenz anpassen und Reconform erneut ausführen. |
| Eine Spur ist nach dem Öffnen verschwunden | Sie ist ausgeblendet. Eine blaue Linie unter der Spur davor zeigt die Stelle. Rechtsklick auf einen Spurkopf, Alle Spuren zeigen. |
| Eine Spur ist nach dem Löschen einer Gruppe stumm | Ihr Ausgang steht auf Kein Ausgang. Im Kanalzug unter AUSGANG ein neues Ziel wählen oder das Löschen {{mit Cmd+Z zurücknehmen}{mit Widerrufen zurücknehmen}}. |
| Die App ist abgestürzt                                | Beim nächsten Start die Wiederherstellung wählen. Die App speichert bei Änderungen alle 30 Sekunden.                                                                             |
{{| Der Support fragt nach dem Protokoll | Im App-Menü voyzSESSION PRO den Eintrag Protokoll im Finder zeigen wählen. Der Finder markiert die Datei `voyzSESSION.log`. |
}{}}| Mehrere Regionen bewegen sich zusammen | Sie sind gruppiert (Kettenglieder vor dem Namen). {{Mit Cmd+Shift+G die Gruppe auflösen.}{Mit Bearbeiten \> Gruppe auflösen trennen.}} |
| Falsche Sprache der Oberfläche                        | Einstellungen \> Allgemein \> Sprache wählen und die App neu starten.                                                                                                          |

### D Marken

Alle in diesem Handbuch genannten Produkt- und Firmennamen sind Marken oder eingetragene Marken ihrer jeweiligen Inhaber. Sie werden nur genannt, um anzugeben, womit voyzSESSION PRO zusammenarbeitet. Die Nennung bedeutet keine Verbindung zu diesen Unternehmen und keine Empfehlung durch sie.
