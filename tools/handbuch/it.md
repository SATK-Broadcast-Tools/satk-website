## 1 Introduzione

voyzSESSION PRO è un software di registrazione e mixaggio (DAW) per produzioni vocali: voice-over e commento fuori campo sulle immagini, doppiaggio, servizi radiofonici, podcast e audiolibri.

Nelle produzioni sulle immagini carichi un video, registri il testo in sincrono ed esporti il mix finito come file audio oppure direttamente nel video{{ o nell'MXF}{}}. Le produzioni solo audio come podcast, audiolibro o servizio radiofonico non hanno bisogno di un video. Per queste ci sono l'editor dello script, i profili di loudness per radio, podcast e audiolibro e {{formati di esportazione come MP2, MP3, FLAC e Opus.}{formati di esportazione come WAV, AAC e FLAC. Un progetto iniziato su iPad si può passare a voyzSESSION PRO sul Mac ([sezione 15.9](#k15-9)).}}

### 1.1 Modalità Assist e modalità Manual

|                   | Modalità Assist                                                       | Modalità Manual                                        |
|-------------------|-----------------------------------------------------------------------|--------------------------------------------------------|
| Pensata per       | Speaker, redattori e montatori senza conoscenze di tecnica del suono  | Fonici e tecnici del suono                             |
| Chi fa il mix     | L'automatismo (AUTO MIX)                                              | Tu stesso, con tutte le funzioni di una DAW professionale                   |
| Uso tipico        | Registrazione e consegna rapida                                       | Montaggio e mix di precisione                          |
| Risultato         | Mix secondo la norma di loudness scelta, con un solo clic             | Pieno controllo su controlli, {{plug-in e automazione}{moduli audio e automazione}}    |

Ciò che AUTO MIX calcola in modalità Assist viene ripreso dalla modalità Manual come punto di partenza. Puoi registrare in entrambe le modalità.

### 1.2 Requisiti di sistema

{{|                   | Consigliato                                        | Minimo                                                  |
|-------------------|----------------------------------------------------|---------------------------------------------------------|
| Mac               | Processore Apple (M1 o successivo)                 | Mac Intel con AVX2 e FMA (funziona, non consigliato)              |
| Sistema operativo | macOS 14 Sonoma o successivo                       | macOS 14 Sonoma                                         |
| Memoria           | 32 GB per progetti oltre 30 minuti con video 4K    | 16 GB                                                   |
| Spazio su disco   | SSD                                                | 5 GB liberi, più lo spazio per il materiale del progetto |
| Audio             | Interfaccia audio con microfono e cuffie           | Microfono integrato o microfono USB                     |

Sui Mac Intel e con meno di 16 GB di memoria l'app mostra una sola volta, al primo avvio, un avviso sull'hardware. Il driver audio per la registrazione remota richiede macOS 13, la videocamera virtuale macOS 12.3. Con macOS 14 entrambi i requisiti sono soddisfatti. Sui Mac Intel l'app richiede un processore con AVX2 e FMA. Li hanno tutti i Mac Intel per cui Apple offre macOS 14; con altri processori l'app mostra un avviso e non si avvia. La trascrizione nell'editor dello script richiede molto più tempo sui Mac Intel che sui Mac con processore Apple.

}{|                   | Consigliato                               | Minimo                                     |
|-------------------|-------------------------------------------|--------------------------------------------|
| iPad              | iPad con processore serie M               | qualsiasi iPad compatibile con iPadOS 26   |
| Sistema operativo | iPadOS 26 o successivo                    | iPadOS 26                                  |
| Spazio            | 5 GB liberi                               | Spazio per il materiale del progetto, più circa 720 MB per il modello vocale |
| Audio             | Interfaccia audio con microfono e cuffie  | Microfono integrato o microfono USB        |

Il modello vocale serve solo a chi trascrive ([sezione 5.2](#k5-2)). L'app funziona a schermo intero e in orizzontale. Se il tuo iPadOS consente una finestra più piccola, tutta l'interfaccia si rimpicciolisce con essa.

}}{{### 1.3 Installazione

1.  Scarica la versione attuale (`voyzsession-<versione>.dmg`) da pegelwerk.com.
2.  Apri il DMG e trascina voyzSESSION PRO nella cartella Applicazioni. La videocamera virtuale funziona solo se l'app si trova lì.
3.  Avvia l'app. macOS chiede l'accesso al microfono. Consentilo, altrimenti non è possibile registrare.
4.  Alla prima apertura del prompter macOS chiede il permesso per il riconoscimento vocale. Consenti anche questo, così il testo può seguire la tua voce.

L'app segnala le nuove versioni con l'etichetta UPDATE nella barra superiore.

}{### 1.3 Installazione

1.  Scarica voyzSESSION PRO dall'App Store.
2.  Apri l'app. iPadOS chiede l'accesso al microfono. Consentilo, altrimenti non è possibile registrare.
3.  Alla prima apertura del prompter iPadOS chiede il riconoscimento vocale. Consenti anche questo, così il testo può seguire la tua voce.

Le nuove versioni arrivano tramite l'App Store.

}}{{### 1.4 Licenza e periodo di prova

Al primo avvio si apre la finestra “voyzSESSION PRO - Licenza”. Mostra due strade affiancate: a sinistra **Prova gratis per 7 giorni**, a destra **Hai già una licenza?** per l'accesso. Sotto c'è la casella del contratto di licenza. Puoi riaprirla in qualsiasi momento con **Licenza...** nel menu dell'app o con l'etichetta della licenza nella barra superiore.

Spunta prima **Accetto il contratto di licenza**. Senza questa casella non partono né la prova né l'accesso; l'app evidenzia allora la riga della casella. **Leggi il contratto di licenza** mostra il contratto nell'app; in seguito lo trovi in **Contratto di licenza...** nel menu dell'app. Dopo il consenso la casella scompare e la finestra indica la versione del contratto accettata.

**Prova:** **Avvia prova** sblocca tutte le funzioni per 7 giorni, senza indirizzo e-mail e una volta per Mac. Un indirizzo per le novità è facoltativo e richiede una propria casella. Un'etichetta nella barra superiore mostra i giorni rimanenti.

**Accesso** dopo l'acquisto, senza password:

1.  Inserisci l'indirizzo e-mail del tuo acquisto e fai clic su **Invia codice**.
2.  Inserisci il codice di 6 cifre dell'e-mail e fai clic su **Accedi**. In alternativa puoi fare clic sul link nell'e-mail.

Se hai una chiave di licenza, al primo avvio fai clic su **Oppure incolla la chiave di licenza dall'e-mail d'acquisto...** sotto **Hai già una licenza?** (il link nell'e-mail d'acquisto apre il campo da solo), incollala in **Chiave di licenza** oppure trascina il file `license.lic` sulla finestra, poi fai clic su **Attiva**.

Il Mac verifica la licenza automaticamente online e per farlo ha bisogno di una connessione a Internet almeno una volta ogni 90 giorni. Con un abbonamento deve inoltre collegarsi una volta dopo ogni rinnovo, quindi circa una volta al mese con l'abbonamento mensile; senza connessione l'app continua a funzionare per altri tre giorni, poi viene bloccata solo l'esportazione. Registrare, montare e mixare non richiedono Internet. **Verifica online** avvia subito la verifica. **Disconnetti questo Mac** libera la licenza per un altro Mac. Per farlo il Mac ha bisogno di una connessione a Internet; se il server delle licenze non è raggiungibile, l'accesso su questo Mac resta attivo. **Acquista licenza** porta al negozio online; con un abbonamento il pulsante si chiama **Gestisci abbonamento**.

**Mac senza Internet:** con una licenza perpetua o un abbonamento annuale puoi attivare un Mac che non è mai collegato.

1.  Nella finestra della licenza fai clic su **Attiva senza Internet...** e poi su **Salva richiesta...**.
2.  Trasferisci il file su un computer con Internet, apri [pegelwerk.com/offline](https://pegelwerk.com/offline), scegli il file e conferma con il codice che ricevi per e-mail. Poi salva il file di licenza.
3.  Sul Mac senza Internet apri il file di licenza con **Apri licenza...** oppure trascinalo sulla finestra della licenza.

Con una licenza perpetua il file di licenza non scade. Con un abbonamento annuale vale fino alla fine del periodo pagato; dopo ogni rinnovo procuratene uno nuovo allo stesso modo, l'app te lo ricorda. **Rilascia questo Mac...** libera la licenza per un altro Mac: senza Internet l'app salva un file di rilascio che carichi sulla stessa pagina web. L'abbonamento mensile e il periodo di prova richiedono Internet.

Al termine del periodo di prova l'app continua ad aprire progetti, riprodurre e registrare; salvataggio ed esportazione sono bloccati finché non accedi o attivi una licenza. Lo stesso vale se il Mac non è riuscito a verificare la licenza online in tempo. Se un abbonamento è scaduto, è bloccata solo l'esportazione; il salvataggio resta possibile. La copia di ripristino continua in ogni caso, il tuo lavoro non va perso.

}{### 1.4 Abbonamento e funzioni gratuite

Puoi registrare e montare senza abbonamento e senza limiti di tempo. Per il mix e la sua esportazione serve un abbonamento.

| Senza abbonamento | Con abbonamento |
|-------------------|-----------------|
| Registrare, anche su più tracce e con un'interfaccia | **AUTO MIX** |
| Aprire un video, prompter | **MIXER** con tutti i moduli audio, compresa la riduzione del rumore |
| Riproduzione e ascolto | Esportazione del mix come file audio o video |
| Tutte le funzioni di montaggio, compreso l'editor dello script con trascrizione | Esportazione di stem e tracce elaborate |
| Tracce montate e singole regioni come file, senza elaborazione del suono | |
| Passaggio del progetto al Mac | |

I tasti **AUTO MIX**, **MIXER** ed **EXPORT** sono sempre visibili. Senza abbonamento si apre la pagina **Abbonamento**; una volta abbonato, prosegue ciò che avevi toccato. Lì scegli un abbonamento annuale o mensile. Il pagamento avviene con il tuo Apple Account. Se l'App Store offre un periodo di prova, è indicato in questa pagina.

- **Esportare senza abbonamento:** tocca **EXPORT** e poi **Esporta le tracce montate senza elaborazione**. Ottieni un file WAV per ogni traccia, con i tuoi tagli, le dissolvenze e la tua correzione del clip gain.
- **Gestire l'abbonamento:** Impostazioni \> **Abbonamento...** mostra lo stato del tuo abbonamento e porta alla sua gestione. **Ripristina acquisti** riporta un abbonamento esistente su un nuovo iPad.
- **Quando l'abbonamento finisce,** tutti i progetti restano. Puoi continuare ad aprirli, riprodurli e montarli, anche quelli con un mix finito.

}}## 2 L'interfaccia

La finestra principale è composta da tre aree fisse: in alto la barra superiore, al centro l'area di lavoro e in basso la barra di trasporto con i pulsanti per la riproduzione e la registrazione. L'area di lavoro mostra sempre la timeline; sopra mostri video, prompter ed editor dello script secondo necessità. Tra l'area di lavoro e la barra di trasporto puoi mostrare la barra di navigazione.

{{}{### 2.9 Uso con le dita

| Gesto | Effetto |
|-------|---------|
| Toccare | Selezionare, premere un tasto, posizionare la testina |
| Tocco prolungato (circa mezzo secondo) | Apre il menu contestuale, per esempio su regioni, intestazioni delle tracce, marker, moduli audio e tasti come **REC** e **PRE** |
| Doppio tocco | Inserire o reimpostare un valore, eliminare un marker |
| Trascinare con un dito | Spostare una regione, creare un intervallo di tempo, muovere un controllo |
| Scorrere con due dita | Scorrere la timeline |
| Avvicinare o allontanare due dita | Zoom: in orizzontale il tempo, in verticale l'altezza delle tracce |

Un tasto bloccato, quando lo tocchi, ne indica il motivo.

**Regioni nella timeline:** trascinando sposti una regione, in qualunque punto la prendi. Se tocchi una regione, compaiono le sue maniglie ([sezione 6.1](#k6-1)).

**Con tastiera, mouse o trackpad:** se colleghi una tastiera, valgono le scorciatoie di questo manuale ([appendice A](#anhang-a)). Con il mouse o il trackpad il clic destro corrisponde al tocco prolungato.

}}### 2.1 Barra superiore

Gli elementi da sinistra a destra:

| Elemento                  | Funzione                                                                                                                                 |
|---------------------------|------------------------------------------------------------------------------------------------------------------------------------------|
{{| FILE                      | Nuovo progetto, Apri, Recenti, Salva, Salva con nome, Modelli ([capitolo 15](#k15))                                                      |}{| Tre linee                 | Menu principale con Modifica, Vista, Impostazioni e le informazioni sull'app ([sezione 2.5](#k2-5)) |
| FILE                      | Nuovo progetto, Apri, Recenti, Salva, Salva con nome, Modelli, passaggio al Mac ([capitolo 15](#k15)) |}}
| PROGETTO...               | Impostazioni del progetto: frequenza di campionamento, frame rate, timecode iniziale, profilo, stile di mix                               |
| {{Nome del progetto con freccia | Le Sue}{Simbolo dell'elenco con freccia | Le tue}} **sessioni**: passare da un progetto all'altro ([sezione 15.4](#k15-4)) |
| VIDEO, PROMPTER, SCRIPT   | Mostra o nascondi video, prompter ed editor dello script sopra la timeline ([sezione 2.2](#k2-2))                                         |
| MIXER                     | Sovrappone il mixer alla finestra principale ([sezione 2.2](#k2-2))                                                                       |
| MEDIA                     | Mostra e nasconde l'archivio media                                                                                                       |
| APRI VIDEO                | Apre un video. Quando un video è caricato, accanto compare una x per rimuoverlo. La rimozione si può annullare.                          |
| LIVELLO                   | Controllo livello per il microfono                                                                                                       |
| A/V...                    | Impostazioni audio e video (interfaccia, ingresso e uscita)                                                                              |

{{Apri il manuale dal menu dell'app: voyzSESSION PRO \> Manuale (Cmd+Shift+/). Il manuale è incluso nell'app e funziona senza connessione a Internet.

Durante il periodo di prova un'etichetta con la scritta PROVA mostra i giorni rimanenti. Se è disponibile una nuova versione, compare un'etichetta UPDATE che porta alla pagina di download.

}{Apri questo manuale dal menu principale con **Manuale**. È incluso nell'app e funziona senza connessione a Internet.

}}### 2.2 Video, prompter ed editor dello script

Sopra la timeline ci sono fino a tre aree. Mostri o nascondi ciascuna separatamente: con **VIDEO**, **PROMPTER** e **SCRIPT** nella barra superiore o nel menu Vista (Cmd+1, Cmd+2, Cmd+3). Un pulsante blu indica che l'area è visibile. La timeline è sempre visibile.

| Visibile                              | Disposizione                                                            |
|---------------------------------------|-------------------------------------------------------------------------|
| Niente                                | Solo la timeline, a tutta altezza                                       |
| Un'area                               | A tutta larghezza                                                       |
| Prompter o editor dello script e video | Testo a sinistra, video a destra                                        |
| Prompter ed editor dello script       | Uno sopra l'altro, il prompter in alto. Con il video, entrambi a sinistra |

- Trascina il separatore sopra la timeline verso l'alto per avere più timeline e verso il basso per avere più spazio sopra.
- Trascina il separatore tra testo e video verso destra per avere più testo e verso sinistra per un video più grande. Il video non diventa mai più largo dell'immagine a quell'altezza; per un'immagine più grande, dagli più altezza.
- Un doppio clic su un separatore ripristina la ripartizione automatica.
- Il progetto salva quali aree sono visibili e dove si trovano i separatori. Un nuovo progetto mostra video e prompter.

**MIXER** sovrappone il mixer alla finestra principale. Un altro clic su **MIXER** o un clic su **VIDEO**, **PROMPTER** o **SCRIPT** lo chiude.

### 2.3 Barra di trasporto

{{- **A sinistra:** Annulla e Ripristina, un interruttore a bilanciere per lo zoom dell'asse temporale e uno per l'altezza delle tracce.
- **Al centro:** }{La barra di trasporto ha due file. Quella superiore serve per registrare e riprodurre, quella inferiore per montare ed esportare.

- **In alto a sinistra:** }}\|\<\< (all'inizio), riavvolgimento, **PLAY/STOP**, **REC**, **LOOP**, avanzamento rapido, \>\>\| (alla fine). Una breve pressione su un tasto di avvolgimento salta di 1 secondo, tenendolo premuto avvolge a velocità crescente fino a 32 volte.
- {{**Contatore di posizione:**}{**In alto al centro, contatore di posizione:**}} mostra la posizione corrente, in rosso durante la registrazione, in verde durante la riproduzione. Dopo un clic puoi inserire un tempo. Con un clic destro scegli la visualizzazione in timecode, minuti:secondi o campioni.
- {{**Gruppo di registrazione:**}{**In alto a destra, gruppo di registrazione:**}} **V-PUNCH** (punch tramite riconoscimento vocale), **PRE** (pre-roll prima della registrazione, da 0 a 10 secondi) e **POST** (post-roll dopo il punch-out).
{{- **A destra:** il selettore}{- **In basso a sinistra:** Annulla e Ripristina, la griglia ([sezione 6.5](#k6-5)), **SHUFFLE** ([sezione 6.3](#k6-3)) e la velocità di riproduzione.
- **In basso a destra:** il selettore}} **ASSIST \| MANUAL**, il tasto dello stile di mix (mostra quello attivo, per esempio **SERVIZIO** o **TRAILER**, [sezione 7.1](#k7-1)), il pulsante **AUTO MIX** (solo in modalità Assist) ed **EXPORT**.

{{Sotto i pulsanti c'è una riga di avviso in cui}{Nella fila inferiore, tra i tasti, c'è una riga di avviso in cui}} l'app segnala l'operazione in corso, per esempio “Calcolo del mix...”. I messaggi di conferma compaiono in verde. Se **AUTO MIX** è illuminato in blu, il mix salvato non corrisponde più al progetto e va ricalcolato.

**Velocità di riproduzione:** il pulsante a destra di **SHUFFLE** mostra la velocità di riproduzione, **1x** di fabbrica. Un clic apre i passi da **0.5x** a **3x**; gli stessi sono in Vista \> **Velocità di riproduzione**. L'intonazione resta invariata. Così ascolti interviste lunghe più velocemente o controlli un passaggio più lentamente. La velocità riguarda solo la riproduzione: esportazione, bounce e registrazione vanno sempre a velocità normale. Durante una registrazione, con una traccia armata, mentre ascolti un ingresso e {{quando il computer non ce la fa}{quando l'iPad non ce la fa}} (allora fino allo stop, con un avviso), la riproduzione va a 1x; il pulsante diventa grigio. La riduzione del rumore segue la velocità scelta. Contatore, testina e immagine mostrano il punto che stai ascoltando. La velocità viene salvata con il progetto.

### 2.4 Barra di navigazione

Mostri e nascondi la barra di navigazione da Vista \> Barra di navigazione. Mostra l'intero progetto come forma d'onda. Un clic salta al punto scelto. Una cornice indica la porzione visibile della timeline, {{che puoi spostare con il mouse}{che puoi spostare con il dito}}.

A sinistra inserisci **START**, **FINE** e **LUNGHEZZA** dell'intervallo. A destra ci sono i pulsanti per i marker: **MK +** imposta un marker, i pulsanti **MK** con la freccia saltano al marker precedente o successivo, **MARKER** mostra tutti i marker e i capitoli per raggiungerli e imposta un capitolo alla testina ([sezione 12.5](#k12-5)). Un progetto può contenere fino a 999 marker.

{{### 2.5 Barra dei menu}{### 2.5 Menu principale e menu File

Il menu principale (le tre linee in alto a sinistra) contiene i menu Modifica, Vista e Impostazioni. Il menu File si apre con **FILE**. Le scorciatoie valgono con una tastiera collegata.}}

| Menu            | Voce                                                                                                        | Scorciatoia         |
|-----------------|-------------------------------------------------------------------------------------------------------------|---------------------|
{{| voyzSESSION PRO | Informazioni su pegelWERK voyzSESSION PRO..., Stream Deck: installa plug-in..., Stream Deck: carica layout |                     |
| voyzSESSION PRO | Manuale                                                                                                     | Cmd+Shift+/         |
| voyzSESSION PRO | Mostra il registro nel Finder                                                                |                     |
| voyzSESSION PRO | Esci da pegelWERK voyzSESSION PRO                                                                           | Cmd+Q               |
}{| Menu principale | Manuale                                                                                                     | Cmd+Shift+/         |
| Menu principale | Informazioni su pegelWERK voyzSESSION PRO...                                                                |                     |
}}| File | Nuovo progetto vuoto | Cmd+N |
| File | Nuovo progetto con traccia voce, Nuovo da modello ([capitolo 15](#k15)) |  |
| File | Apri progetto... | Cmd+O |
| File | Recenti |  |
| File | Salva | Cmd+S |
| File | Salva con nome... | Cmd+Shift+S |
| File | Torna alla versione salvata, Torna a un backup ([capitolo 15](#k15)) |  |
| File | Salva l'attuale come modello... ([capitolo 15](#k15)) |  |
{{| File            | Importa AAF... ([sezione 3.5](#k3-5))                                                                       |                     |
}{| File | Passa al Mac... ([sezione 15.9](#k15-9)) |  |
}}| File | Importa progetto Hindenburg... ([sezione 3.5](#k3-5)) | |
| File            | Reconform... ([sezione 6.13](#k6-13))                                                                       |                     |
| File            | Coda di esportazione... ([sezione 12.9](#k12-9))                                                            |                     |
| Modifica        | Annulla, Ripristina                                                                                         | Cmd+Z, Cmd+Shift+Z  |
| Modifica        | Cronologia annullamenti                                                                                     |                     |
| Modifica        | Taglia, Copia, Incolla                                                                                      | Cmd+X, Cmd+C, Cmd+V |
| Modifica        | Elimina                                                                                                     | Canc o Backspace    |
| Modifica        | Elimina e chiudi lo spazio, Inserisci tempo                                                                 |                     |
| Modifica        | Seleziona tutto                                                                                             | Cmd+A               |
| Modifica        | Posiziona..., Blocca posizione, Imposta il punto di sincro alla testina                                     |                     |
| Modifica        | Aggancia alla griglia (on/off)                                                                              |                     |
| Modifica        | Copri con bip, Camuffa la voce, Copri parole con bip... ([sezione 6.14](#k6-14))             |                     |
| Vista           | Video, Prompter, Editor dello script (on/off) ([sezione 2.2](#k2-2))                                        | Cmd+1, Cmd+2, Cmd+3 |
| Vista           | Barra di navigazione (on/off) ([sezione 2.4](#k2-4))                                                        |                     |
| Vista           | Andamento della loudness (on/off) ([sezione 12.12](#k12-12))                                                |                     |
{{}{| Vista           | Capitoli ([sezione 12.5](#k12-5))                                                                           | Cmd+Shift+K         |
}}| Vista           | Zoom: Zoom avanti, Zoom indietro                                                                            | Cmd+=, Cmd+Meno     |
| Vista           | Zoom: Zoom sulla selezione, Adatta tutto il progetto                                                        | Z, 0                |
| Vista | Velocità di riproduzione: da 0.5x a 3x ([sezione 2.3](#k2-3)) | |
| Impostazioni    | Generale...                                                                                                 | Cmd+,               |
| Impostazioni    | Audio/video...                                                                                              |                     |
| Impostazioni    | Comandi da tastiera... ([sezione 15.5](#k15-5))                                                             | Alt+K               |
| Impostazioni    | Dissolvenza incrociata in sovrapposizione (on/off)                                                          |                     |
{{| Finestra        | Finestra cabina                                                                                             | Cmd+Shift+B         |
| Finestra        | Capitoli                                                                                                    | Cmd+Shift+K         |
| Finestra        | Finestra video                                                                                              | Cmd+9               |
| Finestra        | Video su: Automatico, uno schermo esterno, Come finestra, Mostra timecode ([sezione 13.4](#k13-4)), Hardware video ([sezione 13.5](#k13-5))          |                     |
}{| Impostazioni    | Abbonamento... ([sezione 1.4](#k1-4))                                                                       |                     |
}}
Il menu Modifica è descritto nella [sezione 6.4](#k6-4).

Nuovo progetto, Apri, Salva, Torna alla versione salvata, Backup e Modelli si trovano {{nel pulsante **FILE** della barra superiore e nel menu File.}{nel menu **FILE** della barra superiore.}}

## 3 Primi passi

Questo capitolo ti accompagna dal progetto vuoto alla prima registrazione.

### 3.1 Creare e salvare un progetto

1.  Scegli **FILE** \> **Nuovo progetto vuoto** (Cmd+N). Per registrare solo una voce c'è **Nuovo progetto con traccia voce**, per un podcast **Nuovo da modello** \> **Podcast (4 tracce, -16 LUFS)**. Cmd+O apre un progetto esistente.
2.  Salva subito il progetto con **FILE** \> **Salva...** (Cmd+S){{, preferibilmente su un SSD con spazio sufficiente.}{. Assegnagli un nome. Su iPad i progetti si trovano sempre nella cartella `Projects` dell'app; nell'app File la trovi in **Su iPad** \> **voyzSESSION**.}}

L'app scrive le registrazioni direttamente nella cartella del progetto. In un progetto non ancora salvato, alla prima pressione di **REC** compare il messaggio “La registrazione richiede una cartella di progetto”.

Se lavori spesso con la stessa disposizione delle tracce, crea i nuovi progetti con **FILE** \> **Nuovo da modello** ([capitolo 15](#k15)).

### 3.2 Configurare il dispositivo audio

1.  Nella barra superiore fai clic su **A/V...**.
2.  {{In **USCITA** scegli l'uscita cuffie o la tua interfaccia, in **INGRESSO** il tuo microfono.}{Il dispositivo lo stabilisce iPadOS: se colleghi un'interfaccia o un microfono USB, l'app lo usa automaticamente. Con un'interfaccia a più ingressi scegli l'ingresso nell'intestazione della traccia ([sezione 4.1](#k4-1)).}}
3.  Se ti ascolti direttamente tramite l'interfaccia (Direct Monitor sul dispositivo), lascia attivo **Ascolto hardware diretto (monitor software muto)**. Se questa possibilità manca, disattiva l'opzione. {{In questo caso ti ascolti tramite il software.}{In questo caso ti ascolti tramite l'app. Per farlo ti servono le cuffie, meglio con cavo, perché il Bluetooth ritarda il suono. Con l'altoparlante dell'iPad si innescherebbe un fischio, perciò lì l'app lascia muto il microfono.}}

Registra sempre con le cuffie. Con la riproduzione dagli altoparlanti l'audio del video finisce nel microfono.

### 3.3 Regolare il livello del microfono (Controllo livello)

Apri il Controllo livello con **LIVELLO** nella barra superiore. Nell'impostazione predefinita non compare da solo all'avvio.

1.  {{In alto scegli il microfono.}{In alto controlla l'ingresso.}}
2.  Pronuncia alcune frasi al volume con cui registrerai in seguito.
3.  Regola il guadagno (gain) del preamplificatore sull'interfaccia in modo che l'indicatore segnali “Livello ottimale”.

| Indicazione      | Livello di picco  | Cosa fare                                                          |
|------------------|-------------------|--------------------------------------------------------------------|
| Nessun segnale   | sotto -50 dBFS    | Controlla il cavo, la scelta del microfono e l'alimentazione phantom |
| Troppo basso     | sotto -18 dBFS    | Aumenta il gain sull'interfaccia                                   |
| Livello ottimale | da -18 a -3 dBFS  | Mantieni l'impostazione                                            |
| Troppo alto      | sopra -3 dBFS     | Riduci il gain, altrimenti la registrazione distorce               |

Nella stessa finestra scegli il profilo di loudness, cioè la norma per cui consegni, per esempio EBU/ARD-ZDF o Podcast. La spunta “Non mostrare al prossimo avvio” è attiva di fabbrica. Se vuoi che il Controllo livello compaia a ogni avvio, togli la spunta o attivalo in Impostazioni \> Generale.

### 3.4 Caricare un video

{{1.  Fai clic su **APRI VIDEO** o trascina il file nella finestra.
2.  Sono supportati MP4, MOV, M4V e MXF. WebM non è supportato.
3.  Con un MXF l'app crea prima una copia di riproduzione (proxy). Una barra di avanzamento mostra l'operazione. Alla successiva apertura la copia viene riutilizzata.
}{1.  Tocca **APRI VIDEO** e scegli il file, per esempio da iCloud Drive o da una chiavetta USB.
2.  Sono supportati MP4, MOV e M4V. L'MXF si apre solo con la versione per Mac.
3.  L'app copia il video nella propria cartella. Con file grandi ci vuole un momento. La copia si trova nell'app File, nella cartella `Videos` dell'app; se non ti serve più, eliminala lì.
}}
Se il video ha più di due tracce audio{{, cosa frequente con gli MXF, compare}{, compare}} la finestra “Quali tracce audio vuoi importare?”:

- Metti una spunta su ogni traccia che ti serve. Nell'impostazione predefinita non è selezionata alcuna traccia.
- Con la parentesi accanto a una coppia (1+2, 3+4 ecc.) crei due tracce mono come un'unica traccia stereo.
- **Scegli per ogni riga il ruolo:** Premix IT, Voce, Presa diretta, Musica, Ambiente, Stadio o Effetti. Il ruolo guida in seguito AUTO MIX ([capitolo 7](#k7)).
- **Importa** applica la scelta. Se invece chiudi la finestra, l'intera importazione viene annullata.

I video con una o due tracce audio vengono importati senza domande e senza ruolo.

**Con un modello:** se il progetto contiene tracce contributi vuote provenienti da un modello ([sezione 15.4](#k15-4)), l'audio del video finisce su queste tracce. La finestra è allora precompilata, spunte e ruoli sono impostati come nel modello. Un avviso indica quante tracce vengono assegnate alle tracce già presenti nel modello. Confermi con **Importa**, così vedi un numero di tracce diverso nel nuovo materiale prima che abbia effetto. Con i video con una o due tracce audio l'app assegna le tracce senza domande. L'assegnazione automatica avviene solo se numero di traccia e formato (mono o stereo) corrispondono al modello, altrimenti vengono create nuove tracce come finora.

{{Una sequenza dal montaggio video la importi tramite un file AAF ([sezione 3.5](#k3-5)).

}{}}{{### 3.5 Importare una sequenza dal montaggio (AAF)

Con File \> **Importa AAF...** porti le tracce audio di una sequenza dal montaggio video nel progetto aperto, per esempio da Avid Media Composer, Adobe Premiere Pro o DaVinci Resolve. Le tracce vengono aggiunte, ogni clip si trova nella sua posizione di timecode.

1.  Scegli File \> **Importa AAF...** e apri il file AAF.
2.  Nella finestra “Importa AAF” decidi se attivare **Importa i livelli delle clip dal montaggio**. Nell'impostazione predefinita l'interruttore è disattivato: il volume delle clip e i keyframe di livello del montaggio vengono ignorati e AUTO MIX lavora con il materiale grezzo. Se è attivato, agiscono in aggiunta al livellamento di AUTO MIX, come linea di clip gain sul take.
3.  Fai clic su **Importa**. L'app legge la sequenza e decodifica i media. Una barra di avanzamento mostra l'operazione.
4.  Se dei file multimediali non si trovano nel percorso indicato nell'AAF, compare “File multimediali non trovati”. Con **Scegli cartella...** l'app li cerca in una cartella e nelle sue sottocartelle, con **Importa senza di essi** le clip interessate mancano.
5.  Controlla i ruoli (vedi sotto) e conferma.

I media possono essere incorporati nell'AAF o collegati come file separati, anche come MXF OP-Atom da Avid. Vengono importati clip, nomi delle clip, dissolvenze, pan delle tracce e automazione del pan. Le coppie mono che nel montaggio formano una traccia stereo vengono unite in tracce stereo. In un progetto vuoto l'app prende il timecode iniziale dalla sequenza. Se il progetto contiene già materiale, le clip vengono collocate secondo il timecode del progetto.

**Ruoli:** perché AUTO MIX tratti correttamente le tracce, ogni traccia riceve un ruolo ([sezione 7.1](#k7-1)).

- **Dai nomi delle tracce:** se una traccia mono si chiama per esempio “Voice”, “Voiceover”, “Narrator”, “Sprecher” o “Kommentar”, diventa una traccia voce. Nomi come “Music”, “Musik”, “Atmo” o “FX” danno il ruolo corrispondente.
- **Dal contenuto:** per le tracce senza ruolo nel nome l'app ascolta l'audio e nella finestra “Ruoli dal contenuto” propone un ruolo: Presa diretta, Musica, Effetti o Ambiente. Il parlato viene sempre proposto come presa diretta, perché la traccia voce per il testo fuori campo nasce di solito solo dopo, con la registrazione. Controlla le proposte e, se serve, cambiale. **Senza ruoli dal contenuto** importa queste tracce senza ruolo.
- **Clip senza parlato su tracce di parlato:** se su una traccia di presa diretta o voce c'è una clip senza parlato, per esempio un rumore o il suono dell'ambiente, AUTO MIX la livellerebbe come parlato. L'app elenca queste clip. Le clip spuntate finiscono su una traccia separata con il ruolo adatto. **Lascia le clip sulle loro tracce** importa tutto invariato.

Dopo l'importazione un resoconto riassume che cosa è stato importato e che cosa no. Tra l'altro non vengono importati gli effetti di clip e di traccia, le variazioni di velocità (le clip scorrono alla velocità originale), il pan su singole clip e le forme di dissolvenza particolari, che vengono sostituite dalla forma standard. Per le clip con più di due canali vengono importati i canali 1 e 2. L'importazione non è possibile durante una registrazione o un salvataggio.

}{### 3.5 Importare un progetto Hindenburg

}}{{**Importare un progetto Hindenburg:** File \>}{Con File \>}} **Importa progetto Hindenburg...** {{aggiunge allo stesso modo un progetto}{aggiungi un progetto}} Hindenburg (file `.nhsx`) al progetto aperto.{{ Puoi anche trascinare il file nella finestra.}{}}

- Vengono importati le tracce, le regioni con posizione, durata e nome, le dissolvenze, le regioni e tracce silenziate, il pan, i gruppi di regioni, il testo esistente con gli interlocutori e il raccoglitore.
- **Importa i livelli delle regioni e il volume delle tracce** è disattivato per impostazione predefinita{{, come per l'AAF.}{.}} Se attivato, vengono importati i livelli delle regioni, le curve di livello e il volume delle tracce.
- In un progetto vuoto vengono importati anche i capitoli, i marker e i dati dell'episodio. Se il progetto contiene già materiale, i capitoli diventano marker.
- Le tracce Speak, Interview, Ambience e Music ricevono il ruolo dal nome.
- Gli effetti e il solo non vengono importati. Il rapporto dopo l'importazione li indica.
- I file audio del progetto devono essere raggiungibili. Altrimenti l'app chiede la cartella.

### 3.6 Prima registrazione

1.  Nell'intestazione della traccia voce fai clic su **R** per armare la traccia. Il tasto si illumina in rosso.
2.  Premi **REC**{{ o il tasto R}{}}. Dopo il pre-roll (**PRE**, impostazione predefinita 4 secondi) inizia la registrazione.
{{3.  Ferma registrazione e riproduzione con la barra spaziatrice. **STOP REC** o il tasto R termina solo la registrazione, la riproduzione continua.
}{3.  Ferma registrazione e riproduzione con **PLAY/STOP**. **STOP REC** termina solo la registrazione, la riproduzione continua.
}}{{4.  Con la barra spaziatrice riproduci la registrazione.}{4.  Con **PLAY/STOP** riproduci la registrazione.

La registrazione continua se passi a un'altra app o blocchi l'iPad. Finché l'app registra o riproduce, lo schermo non si spegne da solo. Una chiamata termina la registrazione; ciò che è stato registrato fino a quel momento resta.}}

Il [capitolo 4](#k4) descrive la registrazione in dettaglio, il [capitolo 7](#k7) il mix automatico e il [capitolo 12](#k12) l'esportazione.

## 4 Registrare

Si registra su ogni traccia armata. Più tracce possono essere armate contemporaneamente e ognuna è udibile, come nelle altre DAW.

### 4.1 Intestazione della traccia

| Tasto    | Nome                          | Funzione                                                                                                                                        |
|----------|-------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|
| R        | Armare                        | REC registra su questa traccia.{{ Alt+clic agisce su tutte le tracce.}{}}                                                                             |
| I        | Ascolto ingresso (INPUT ONLY) | On: l'ingresso è sempre udibile, anche durante la riproduzione e senza R. Off (Auto Input): con la traccia armata l'ingresso è udibile solo da fermo e durante la registrazione. Si registra solo con R. |
| M        | Mute                          | Silenzia la traccia                                                                                                                             |
| S        | Solo                          | Ascolta solo questa traccia                                                                                                                     |
| AC       | AutoCut                       | Taglia automaticamente la registrazione successiva in corrispondenza delle pause                                                                |
| MM      | Mic Mix | Mix automatico di più microfoni: la traccia che sta parlando resta in primo piano, le altre vengono attenuate. Ogni clic passa al livello successivo (da MM1 a MM3, poi spento) |
| IMPORT   | Importa                       | Porta un file audio su questa traccia                                                                                                           |
| Ingresso | Selezione ingresso            | Ingresso dell'interfaccia che va sulla traccia                                                                                                  |

Il tasto I compare quando l'ascolto hardware diretto {{è disattivato, e sempre sulle tracce con ingresso voyzSESSION Return.}{è disattivato ([sezione 15.2](#k15-2)).}} Puoi attivare e disattivare **R** e **I** anche durante la riproduzione; il suono prosegue senza interruzioni.

Il tasto MM compare sulle tracce voce e di presa diretta. Tutte le tracce con MM formano un unico gruppo, voce e presa diretta insieme. Agisce da due tracce in su, allo stesso modo in ascolto e nell'esportazione. MM2 e MM3 danno a una traccia la precedenza sulle tracce con MM1. Su una traccia stereo contano entrambi i canali.{{ Il cue verso lo speaker riceve le tracce senza questa attenuazione.}{}} Se MM non si può attivare, il sidechain della traccia dipenderebbe dal suo stesso gruppo ([sezione 8.6](#k8-6)); l'app lo segnala.

Crei nuove tracce con **+ Tracce** sopra le intestazioni delle tracce. Nella finestra **Nuove tracce** scegli **Numero** (da 1 a 16), **Formato** (mono o stereo), **Ruolo** e **Uscita** e fai clic su **Crea**. Le tracce voce sono sempre mono. Nell'impostazione predefinita l'uscita è **Gruppo del ruolo**: le tracce voce vanno nel gruppo VOICE, le tracce con qualsiasi altro ruolo nel gruppo IT. Se questo gruppo manca, la nuova traccia va sul master. Un'altra uscita si sceglie qui solo in modalità Manual ([sezione 8.4](#k8-4)). Ogni nuova traccia riceve il successivo ingresso libero dell'interfaccia. Un progetto ha al massimo 32 tracce.

Con un clic destro sull'intestazione della traccia o con l'icona a ingranaggio raggiungi altri comandi:

- **Rinomina ...**, **Uscita** ([sezione 8.4](#k8-4)), **Sposta su**, **Sposta giù**
- **Voce di riferimento** (solo tracce voce), unione o divisione stereo, **Vista**
- **Ruolo:** cambia il ruolo della traccia, anche quello di una traccia voce. Se una traccia voce riceve un altro ruolo, diventa una traccia contributi. Questo non è possibile con la traccia audio di un video. Solo una traccia mono può diventare una traccia voce.
- **Duplica traccia**, **Disattiva** o **Attiva**, **Nascondi traccia**, **Mostra tutte le tracce**, **Altezza traccia** ([sezione 6.9](#k6-9))
- **Renderizza sul posto...** (solo in modalità Manual, [sezione 12.11](#k12-11))
- **Elimina traccia**

Puoi spostare le tracce anche trascinandone l'intestazione. {{Con Cmd+clic o Shift+clic selezioni più tracce.}{Per selezionare più tracce serve una tastiera collegata: tieni premuto Cmd o Shift e tocca le intestazioni delle tracce.}} L'ultima traccia voce non può essere eliminata. Il colore di una traccia si cambia nel mixer con un doppio clic sul nome della traccia.

### 4.2 Pre-roll, conteggio e post-roll

- **PRE** (pre-roll) stabilisce per quanto tempo il video scorre prima del punto di registrazione. Puoi impostare da 0 a 10 secondi, l'impostazione predefinita è 4 secondi. Con un doppio clic sul numero inserisci un valore.
- **POST** (post-roll) stabilisce per quanto tempo la riproduzione prosegue dopo la fine di una registrazione nell'intervallo.
- Durante il pre-roll il pulsante esegue un conto alla rovescia (per esempio “**PRE** 3.2s”), poi mostra **STOP REC**. Una pressione durante il pre-roll annulla. Durante la registrazione termina solo la registrazione e la riproduzione continua: così puoi entrare e uscire più volte in un solo passaggio. {{La barra spaziatrice ferma entrambe.}{**PLAY/STOP** ferma entrambe.}}
- **REC durante la riproduzione** registra subito dalla testina, senza salto e senza pre-roll (punch-in in corsa). Il pre-roll vale solo per l'avvio da fermo.
- Se registri sopra un take esistente, la nuova registrazione sostituisce la parte sovrapposta. Ciò che si trova prima e dopo resta invariato. Un take coperto interamente dalla nuova registrazione non viene scartato. Finisce nell'elenco dei take ([sezione 4.6](#k4-6)).

**Conteggio e streamer:** con un clic destro su **PRE** scegli come viene annunciato l'attacco.

| Voce                   | Effetto                                                                                                                          |
|------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| Clic ogni secondo      | Un clic in ogni secondo del pre-roll (impostazione predefinita)                                                                  |
| Tre bip (ADR)          | Bip a 1 kHz a 3, 2 e 1 secondo prima dell'attacco, il quarto bip resta muto. Con un pre-roll più breve suonano solo i bip rimanenti. |
| Nessun conteggio       | Nessun suono nel pre-roll                                                                                                        |
| Streamer sull'immagine | Una barra bianca scorre da sinistra a destra durante il pre-roll e raggiunge il bordo destro esattamente all'attacco            |

{{Il conteggio si sente anche nel cue, quindi in cabina e presso lo speaker della registrazione remota. Lo streamer è mostrato dalla finestra cabina e dalla finestra video sopra l'immagine. Nella finestra principale scorre nella striscia del timecode sotto il video.}{Lo streamer scorre nella striscia del timecode sotto il video.}} La scelta vale per tutti i progetti, come la durata del pre-roll.

### 4.3 Intervallo, loop e punch

In alto nel righello c'è una fascia per un intervallo. Questo intervallo vale sia per il loop sia per la registrazione nell'intervallo.

- **Creare un intervallo:** trascina nella fascia vuota. Trascinando un bordo cambi la lunghezza, trascinando al centro sposti l'intervallo, un doppio clic lo elimina. Inizio, fine e lunghezza si possono inserire anche nella barra di navigazione.
- **LOOP**{{ o il tasto L ripete}{ ripete}} l'intervallo. Se non è impostato alcun intervallo, l'app usa la porzione visibile.
- **Registrazione solo nell'intervallo (punch):** un clic destro su **REC** commuta tra “Registra fino a STOP” e “Registra nell'intervallo”. Nel secondo caso l'intervallo appare in arancione e la registrazione inizia e finisce esattamente ai suoi bordi. Se premi REC durante la riproduzione prima dell'intervallo, la registrazione attende il suo inizio. Fino ad allora il pulsante mostra il tempo di attesa (per esempio “**PUNCH** 2.5s”). All'interno dell'intervallo la registrazione inizia subito. Se la testina è dopo l'intervallo o poco prima della sua fine, la riproduzione si ferma e la registrazione parte come da fermo, con pre-roll.

### 4.4 Voice Punch

Con **V-PUNCH**, dopo un errore di lettura, imposti il punto di ingresso con la voce:

1.  Premi **V-PUNCH**.
2.  Pronuncia le ultime parole corrette prima dell'errore.
3.  L'app cerca questo punto, colloca l'ingresso nella pausa successiva, riproduce il pre-roll e avvia la registrazione. Da lì riprendi a leggere.

{{Con Shift+clic su **V-PUNCH** pronunci anche}{Se tieni premuto **V-PUNCH**, puoi scegliere nel menu **Sostituisci solo l'errore (poi di' come continua)**. Allora pronunci anche}} le prime parole dopo l'errore. In questo caso viene sostituita solo la parte errata e l'originale prosegue dopo.

Requisiti: il progetto è salvato, il prompter è visibile, il trasporto è fermo, una traccia voce è armata, il riconoscimento vocale di {{macOS}{iPadOS}} è consentito e il take è già trascritto.

### 4.5 Marker

| Comando                           | Funzione                                         |
|-----------------------------------|--------------------------------------------------|
{{| Alt+M o MK +                      |}{| MK + (tastiera: Alt+M)            |}} Imposta un marker alla testina                    |
{{| da 1 a 9                          |}{| Tastiera: da 1 a 9                |}} Imposta un marker nello slot da 1 a 9            |
{{| da Shift+1 a Shift+9              |}{| Tastiera: da Shift+1 a Shift+9    |}} Salta al marker da 1 a 9                         |
{{| Alt+virgola, Alt+punto            |}{| MK con freccia (tastiera: Alt+virgola, Alt+punto) |}} Al marker precedente o successivo                |
| Trascinare la bandierina          | Sposta il marker                                 |
| Clic sull'etichetta               | Assegna un nome al marker                        |
| Doppio clic sulla bandierina      | Elimina il marker (si può annullare)             |

**Marker da un file:** se un file WAV importato contiene marker, per esempio di un registratore, l'app li colloca nel punto giusto e indica quanti sono. Annulla rimuove prima solo i marker, l'importazione resta.

**Timer per l'automazione radio:** un clic destro sulla bandierina apre un menu. In **Timer per l'automazione radio (cart)** scegli che cosa succede in quel punto, per esempio “Fine dell'intro, inizia la voce” o “Avvia l'elemento successivo”. Il marker porta allora l'identificativo come nome, per esempio `INTe`. **Nessun timer** lo toglie. La [sezione 12.8](#k12-8) spiega come i timer arrivano nel file.

### 4.6 Take per area di registrazione (elenco dei take)

Se registri più volte lo stesso punto, nessun passaggio va perso. Un take coperto interamente da una nuova registrazione finisce nell'elenco dei take. I take coperti solo in parte vengono tagliati come prima. Nella timeline suona sempre solo l'ultimo take scelto.

Con un clic destro sul take apri il sottomenu **Take**. Dopo il nome c'è il numero di take, per esempio “Take (3)”.

- In cima, con il segno di spunta, c'è il take che suona in quel momento. Sotto seguono gli altri take di questa area di registrazione.
- Un clic su un altro take lo scambia con quello che suona. Il take scelto va nella sua posizione di registrazione, quello precedente va nell'elenco. Si scambia sempre un take intero.
- **Valutazione** assegna al take che suona da 1 a 5 punti oppure **Nessuna valutazione**. I punti compaiono nell'elenco come stelle dopo il nome.
- **Elimina gli altri take** elimina dall'elenco gli altri take di questa area di registrazione. I loro file risultano poi inutilizzati (archivio media, gruppo INUTILIZZATI).

Ognuna di queste azioni si può annullare. L'elenco dei take viene salvato con il progetto. Inserisci tempo ed Elimina e chiudi lo spazio portano con sé i take dell'elenco. Duplica traccia riprende solo il take che suona. Finché una traccia ha un elenco dei take, non può essere unita in una traccia stereo né divisa. Elimina prima gli altri take.

Se un take più corto è stato scambiato con uno più lungo, dopo di esso può restare un vuoto, perché il take più lungo aveva già tagliato lì la registrazione precedente.

{{## 5 Prompter, editor dello script e finestra cabina}{## 5 Prompter ed editor dello script}}

Durante la registrazione il prompter mostra il testo da leggere e segue la voce. L'editor dello script mostra il parlato come testo. Lì puoi tagliare l'audio selezionando ed eliminando parole.

### 5.1 Prompter

Con **CARICA SCRIPT** apri un file di testo in formato .txt, .rtf o .pdf (PDF solo con livello di testo). {{Puoi anche trascinare il file nella finestra o incollare il testo con Cmd+V.}{Oppure tocca **EDIT** e incolla il testo.}}

Mentre parli, {{il riconoscimento vocale di macOS ascolta}{il riconoscimento vocale di iPadOS ascolta}} e fa avanzare la riga corrente. {{Se scorri con la rotella del mouse,}{Se sposti il testo con due dita,}} l'inseguimento si sospende per 8 secondi. Se il prompter non riesce a seguire la voce, per esempio perché manca la funzione di dettatura, mostra un avviso. Se la dettatura {{è disattivata in macOS, macOS invia}{è disattivata in iPadOS, iPadOS invia}} l'audio del microfono ai server di Apple per il riconoscimento e il prompter segue con ritardo. Se è attivata, {{il Mac riconosce la voce da solo}{l'iPad riconosce la voce da solo}}.

| Comando                               | Funzione                                                                                                     |
|---------------------------------------|--------------------------------------------------------------------------------------------------------------|
| LANG                                  | Lingua del riconoscimento vocale, indipendente dalla lingua dell'app                                         |
| EDIT / FINE                           | Modifica direttamente il testo. Nel frattempo il riconoscimento vocale è in pausa.                           |
| A- / A+, Cmd+Meno / Cmd+Più / Cmd+0   | Dimensione del carattere                                                                                     |
| Tasti freccia                         | Una parola avanti o indietro                                                                                 |
| Pagina su, Pagina giù                 | 20 parole avanti o indietro                                                                                  |
| Home                                  | All'inizio del testo                                                                                         |
| Clic su una parola                    | La parola diventa la riga corrente. Se il testo è collegato a una registrazione, salta anche la timeline.    |
| DAL TAKE                              | Crea un testo per il prompter dalla trascrizione di una registrazione                                        |

### 5.2 Editor dello script

L'editor dello script mostra la trascrizione di tutte le tracce voce e di presa diretta, ogni traccia nel suo colore. {{La trascrizione avviene sul Mac stesso.}{La trascrizione avviene direttamente su iPad, le tue registrazioni non vengono inviate da nessuna parte.}} Parte appena l'editor dello script è visibile e da lì comprende anche ogni nuova registrazione. Quando è nascosto, l'app trascrive solo se una funzione ha bisogno del testo (Voice Punch, **DAL TAKE** nel prompter) o se in Impostazioni \> Generale è attivo “Trascrivi automaticamente le registrazioni”. Se un progetto importato contiene già una trascrizione ([sezione 3.5](#k3-5)), l'editor dello script si apre da solo.

{{}{**Caricare il modello vocale:** per trascrivere l'app ha bisogno di un modello vocale. La prima volta chiede “Caricare il modello vocale?”. **Carica** scarica da Internet circa 720 MB, una volta sola e preferibilmente con il Wi-Fi. Nel frattempo puoi continuare a lavorare, e il caricamento prosegue anche se cambi app. Dopo, la trascrizione funziona senza Internet.

}}**Interviste importate:** un file audio importato ha inizialmente “Nessun ruolo”, a meno che il suo nome non contenga una sigla come “OT” o “DX”. Senza ruolo non viene trascritto. Scegli **Presa diretta** con il tasto del ruolo nell'intestazione della traccia e la traccia viene trascritta ([sezione 7.1](#k7-1)). Le tracce con altri ruoli, come musica, effetti o ambiente, non vengono trascritte.

- **Trascrivi** compare finché non c'è ancora testo. Se il testo manca solo in alcuni take, il pulsante si chiama **Trascrivi mancanti**.
- Un clic su una parola porta la testina nella pausa precedente.
- **Tagliare l'audio:** {{seleziona le parole trascinando e premi Canc.}{seleziona le parole trascinando, tieni premuto il dito sulla selezione e scegli **Elimina**.}} L'app taglia via l'audio, colloca i tagli nelle pause più vicine e chiude il vuoto. L'operazione si può annullare in un solo passaggio. Vengono tagliate solo le tracce del parlato (Voce, Presa diretta), anche con **Rimuovi intercalari**. Musica, ambiente ed effetti proseguono senza taglio; la loro automazione con i ducking dell'AUTO MIX, le curve di gruppo e AUX, i marker e i capitoli seguono il parlato. In un progetto con video lo spazio resta, così il suono resta sincronizzato con l'immagine.
- **Spostare frasi:** {{seleziona le parole e premi Cmd+X (Cmd+C copia soltanto). Poi fai clic sulla parola davanti alla quale devono stare e premi Cmd+V.}{seleziona le parole, tieni premuto il dito sulla selezione e scegli **Taglia** (**Copia** le lascia al loro posto). Poi tieni premuto il dito sulla parola davanti alla quale devono stare e scegli **Incolla**.}} Testo e suono si spostano insieme, le tracce del parlato fanno spazio in quel punto, musica e ambiente proseguono senza taglio. Insieme alla frase si spostano anche l'attenuazione della musica, l'automazione e i marker e i capitoli che si trovano in quel punto. In un progetto con video non si può incollare nel testo; incolla nella timeline.
- **Correggere una parola:** doppio clic sulla parola, modifica il testo, premi Return. Cambia solo il testo, non l'audio.
- **Riconoscere gli interlocutori:** se su una traccia si sentono più persone, fai clic su **Interlocutori** e scegli **Riconosci interlocutori**, poi il numero, da 2 a 6, o **Numero sconosciuto**. Se più tracce hanno testo, scegli prima la traccia. {{Il riconoscimento avviene sul Mac stesso.}{Il riconoscimento avviene direttamente su iPad.}} Il testo indica poi chi parla, per esempio “Interlocutore 1”. Se due voci si somigliano, indica il numero esatto.
- **Cambiare un nome:** fai clic sul nome, scrivi quello nuovo, premi Return. Il nome cambia in tutto il progetto. Due interlocutori con lo stesso nome vengono considerati una sola persona.
- **Assegnare un interlocutore:** seleziona le parole, fai clic destro e scegli **Assegna interlocutore**, poi un nome o **Nuovo interlocutore**. Così correggi i punti in cui il riconoscimento ha sbagliato.
- **Metti ogni interlocutore su una traccia propria** (pulsante **Interlocutori**) divide la traccia per persona. Le nuove tracce prendono il nome degli interlocutori e le impostazioni della traccia originale. Le posizioni nella timeline non cambiano. **Rimuovi i nomi degli interlocutori** toglie i nomi da questa traccia.
- Quando l'editor dello script è stretto, il pulsante **Interlocutori** è nascosto. In quel caso apri il menu con un clic destro nel testo.
- **Rimuovi intercalari** cerca parole riempitive come “ehm”, **Ricerca testo** trova punti nella trascrizione.
- **TEXT EXPORT** salva la trascrizione o i sottotitoli (SRT, VTT, TXT, JSON).
- **Copri con bip** e **Camuffa la voce:** seleziona le parole e scegli il comando con il clic destro ([sezione 6.14](#k6-14)).

I tempi delle parole servono come orientamento. Per tagli molto precisi conviene ascoltare il risultato.

{{### 5.3 Finestra cabina

La finestra cabina (Finestra \> Finestra cabina, Cmd+Shift+B) è pensata per un monitor nella cabina dello speaker collegato via HDMI. Mostra a sinistra il prompter e a destra l'immagine con il timecode. Durante la registrazione compare una cornice rossa, durante il pre-roll il timecode diventa rosso. Il prompter nella finestra cabina scorre in sincrono con il prompter della finestra principale. Se è collegato un secondo schermo, la finestra si apre lì a schermo intero.

}{}}## 6 Montaggio nella timeline

La timeline mostra tutte le tracce ed è sempre visibile nella finestra principale. Guadagna spazio se nascondi le aree sopra o trascini il separatore verso l'alto ([sezione 2.2](#k2-2)). Qui tagli i take, li sposti e applichi le dissolvenze.

### 6.1 Modificare i take

{{La metà superiore e la metà inferiore di un take reagiscono in modo diverso:

| Zona                            | Trascinando                                                     |
|---------------------------------|-----------------------------------------------------------------|
| Metà inferiore                  | Sposti il take                                                  |
| Metà superiore                  | Selezioni un'area gialla nel take                               |
| Bordo sinistro o destro         | Accorci o allunghi il take (trim)                               |
| Maniglia della dissolvenza nell'angolo | Imposti la dissolvenza in entrata o in uscita                   |
| Area libera di una traccia      | Crei un intervallo di tempo su più tracce ([sezione 6.3](#k6-3)) |

- Cmd+clic aggiunge take alla selezione, Cmd+A seleziona tutti i take.
}{**Trascinando** sposti un take, in qualunque punto lo prendi, anche su un'altra traccia. **Toccandolo** lo selezioni e ne mostri le maniglie:

| Maniglia sul take toccato | Effetto |
|---------------------------|---------|
| Trascinare la barra sul bordo sinistro o destro | Accorciare o allungare il take (trim) |
| Trascinare il punto rotondo accanto al bordo | Impostare la dissolvenza in entrata o in uscita |
| Toccare il tasto con il valore in dB | Impostare il clip gain ([sezione 6.8](#k6-8)) |
| Toccare **M** | Silenziare il take |
| Toccare **X** | Eliminare il take |
| Trascinare nella metà superiore | Selezionare un'area gialla nel take |

Se un take è molto basso o stretto, non tutti i tasti ci stanno. Allora ingrandisci con due dita oppure tieni premuto il dito sul take: il menu contiene tutti i comandi. Trascinando sull'area libera di una traccia crei un intervallo di tempo ([sezione 6.3](#k6-3)).

- Per selezionare più take serve una tastiera collegata: tieni premuto Cmd e tocca i take. Modifica \> **Seleziona tutto** seleziona tutti i take.
}}- Con il tasto Control o Shift premuto un take trascinato cambia solo traccia, la posizione temporale resta invariata. Nel righello compare “TEMPO BLOCCATO”.
- Trascinando, il take si aggancia alla griglia ([sezione 6.5](#k6-5)). Con il tasto Alt premuto non si aggancia.
- Cmd+freccia su o giù sposta il take sulla traccia adiacente, con Shift ne crea una copia.
- Freccia sinistra o destra sposta la selezione di un fotogramma, con Shift di un secondo.
- Un take con posizione bloccata non si può spostare ([sezione 6.6](#k6-6)).

### 6.2 Tagliare, eliminare, copiare

{{}{Con il dito, tieni premuto su un take: **Dividi qui** lo divide in quel punto; ci sono inoltre Elimina, Silenzia e gli altri comandi. Taglia, Copia, Incolla ed Elimina si trovano anche nel menu principale, in **Modifica**. Con una tastiera collegata valgono questi tasti:

}}| Comando                                                        | Scorciatoia           |
|----------------------------------------------------------------|-----------------------|
| Dividere alla testina o ritagliare l'area selezionata          | Cmd+E                 |
| Tagliare                                                       | Cmd+X                 |
| Copiare, incollare                                             | Cmd+C, Cmd+V          |
| Eliminare                                                      | Canc o Backspace      |
| Duplicare                                                      | Cmd+D                 |
| Silenziare il take                                             | M                     |
| AutoCut (rimuove il silenzio)                                  | S                     |
| Taglia l'inizio fino alla testina, Taglia la fine dalla testina | Q, W |
| Riponi la selezione nel raccoglitore 1-9 ([sezione 6.11](#k6-11)) | Cmd+Alt+1-9 |
| Annullare, ripristinare                                        | Cmd+Z, Cmd+Shift+Z    |

- **Copia** e **Taglia** agiscono su un intervallo di tempo, se ne è selezionato uno, altrimenti su tutti i take selezionati. Di un intervallo di tempo viene ripreso solo il pezzo che si trova nell'intervallo. Più take mantengono la loro posizione reciproca, anche su più tracce.
- **Taglia** ed **Elimina** rimuovono il pezzo nell'intervallo di tempo. Il vuoto resta, nulla si sposta. Se non è selezionato alcun intervallo di tempo, {{Canc elimina i take selezionati}{il comando elimina i take selezionati}}.
- **Incolla** inserisce il contenuto all'inizio dell'intervallo di tempo selezionato, altrimenti alla testina. La traccia di destinazione è la traccia più in alto dell'intervallo di tempo, altrimenti la traccia selezionata, altrimenti la traccia del take selezionato. I contenuti di più tracce occupano le tracce visibili sottostanti nello stesso ordine. Ciò che viene incollato sovrascrive quello che si trova sotto. Se le tracce non bastano, l'app segnala “Non ci sono abbastanza tracce sotto la traccia di destinazione per incollare”.
- **Q** accorcia il take dall'inizio fino alla testina, **W** dalla testina fino alla fine. Entrambi agiscono sui take selezionati sotto la testina, altrimenti sul take sotto la testina in ogni traccia selezionata. Senza Shuffle lo spazio resta, con Shuffle la traccia scorre in avanti ([sezione 6.3](#k6-3)).

I pezzi divisi ricevono nomi progressivi, per esempio “Take 3-01” e “Take 3-02”.

{{Il clic destro su un take}{Un tocco prolungato su un take}} offre tra l'altro: **Rinomina ...**, **Sostituisci audio...**, **Esporta regione come file...** ([sezione 12.10](#k12-10)), **Silenzia**, **Rimuovi silenzi (AutoCut)**, **Rimuovi selezione**, **Mantieni solo selezione**, **Dissolvenza / Dissolvenza incrociata (F)**, **Dividi qui**, **Abilita lo stretch - poi trascina il bordo**, i comandi del clip gain ([sezione 6.8](#k6-8)), **Copri con bip** e **Camuffa la voce** ([sezione 6.14](#k6-14)), **Take** ([sezione 4.6](#k4-6)), **Posiziona...**, **Sposta al timestamp originale**, **Cerca canali del registratore da campo...**, **Blocca posizione**, **Imposta qui il punto di sincro**, le forme delle dissolvenze, **Sposta take**, **Copia take** ed **Elimina**. Un clic destro su un punto vuoto offre “Inserisci audio qui...”.

### 6.3 Intervallo di tempo su più tracce

Se trascini su un punto libero di una traccia, si crea un intervallo di tempo. Se mentre trascini ti sposti verso l'alto o verso il basso su altre tracce, l'intervallo vale per tutte queste tracce. Anche l'area gialla selezionata in un take si può trascinare su altre tracce. Diventa allora un intervallo di tempo su più tracce. L'intervallo appare in giallo su tutta l'altezza della traccia.

- Un breve clic senza trascinare posiziona solo la testina.
{{- Shift+clic estende l'intervallo fino al punto e alla traccia cliccati.
}{}}- Qualsiasi altro clic annulla l'intervallo.
- Le tracce nascoste non fanno parte dell'intervallo.
- Inizio e fine si agganciano alla griglia, con Alt no.

Un clic destro nell'intervallo apre un menu con **Taglia**, **Copia**, **Elimina**, **Elimina e chiudi lo spazio** e **Inserisci tempo**. Gli stessi comandi si trovano nel menu Modifica.

**Elimina e chiudi lo spazio** rimuove l'intervallo di tempo dall'intero progetto. Tutto ciò che segue si sposta verso l'inizio, su tutte le tracce, anche se l'intervallo è stato tracciato solo su alcune tracce. Si spostano anche take, curve di automazione di tracce, gruppi, bus AUX, master e VCA, {{automazione dei plug-in, marker}{marker}} e capitoli. Un marker all'interno dell'intervallo rimosso si sposta al suo inizio.

**Inserisci tempo** è l'operazione opposta. Al bordo iniziale dell'intervallo viene inserito silenzio della lunghezza dell'intervallo, anche qui per l'intero progetto. I take che superano il bordo iniziale vengono divisi lì, la parte destra si sposta verso la fine. Automazione, marker, capitoli e i take dell'elenco dei take si spostano insieme.

Ciascuno dei due comandi è un singolo passo di annullamento. Il video non si sposta, l'app lo segnala. Se dopo il bordo iniziale ci sono take con posizione bloccata, l'app non esegue il comando e segnala “... regioni bloccate verrebbero spostate - sbloccale prima”. Se non è selezionato alcun intervallo, segnala “Seleziona prima un intervallo - trascina sulle tracce”. Anche un'area gialla selezionata all'interno di un take conta come intervallo di tempo.

**Shuffle:** il pulsante **SHUFFLE** nella barra di trasporto, accanto al pulsante della griglia, attiva e disattiva la modalità di editing Shuffle, così come Modifica \> **Shuffle**. Quando è attivo, il testo è blu. In modalità Shuffle, **Elimina** e **Taglia** chiudono lo spazio, **Incolla** fa posto, e **Q** e **W** accorciano senza lasciare spazio. A differenza di **Elimina e chiudi lo spazio**, scorrono solo le tracce interessate: per un intervallo di tempo le sue tracce, per i take selezionati le loro tracce. Tutte le altre tracce, i marker, i capitoli, i gruppi e i bus AUX restano dove sono. Incollando, tutte le tracce di destinazione si spostano della lunghezza di ciò che è stato copiato, così restano sincronizzate. Un take bloccato dopo la modifica impedisce alla sua traccia di spostarsi. In un progetto con video l'immagine non si sposta e l'app lo segnala. Ogni comando è un passo di annullamento. L'impostazione viene salvata con il progetto.

### 6.4 Menu Modifica e cronologia annullamenti

Il menu **Modifica** {{nella barra dei menu contiene gli stessi comandi dei tasti. Menu e tasti attivano la stessa funzione.}{si apre dal menu principale (le tre linee in alto a sinistra).}}

- **Annulla** e **Ripristina** indicano il passo interessato, per esempio “Annulla: Sposta regione”. I passi senza un nome proprio si chiamano “Modifica”.
- **Cronologia annullamenti** elenca i passi numerati, il più recente in alto. Un clic su una voce annulla tutti i passi fino a questa compresa. Sotto, in “{{Annullato - fai clic per ripristinare}{Annullato - tocca per ripristinare}}”, si trovano i passi annullati. Un clic li ripristina fino a quella voce.
- **Taglia**, **Copia**, **Incolla** ed **Elimina** agiscono come descritto nella [sezione 6.2](#k6-2). **Incolla** è grigio finché non è stato copiato nulla.
- **Elimina e chiudi lo spazio** e **Inserisci tempo** sono attivi solo con un intervallo di tempo selezionato ([sezione 6.3](#k6-3)).
- **Seleziona tutto** seleziona tutti i take.
- **Posiziona...**, **Blocca posizione** e **Imposta il punto di sincro alla testina** agiscono sul take selezionato ([sezione 6.6](#k6-6)).
- **Aggancia alla griglia** attiva e disattiva la griglia ([sezione 6.5](#k6-5)).
- **Copri con bip**, **Camuffa la voce** e **Copri parole con bip...** sostituiscono dei passaggi con un bip o con una voce camuffata ([sezione 6.14](#k6-14)).
- **Shuffle** attiva e disattiva la modalità di editing Shuffle ([sezione 6.3](#k6-3)).
- **Preascolta il taglio** riproduce fino all'intervallo selezionato, lo salta e continua ([sezione 6.15](#k6-15)).
- **Raggruppa regioni** e **Separa il gruppo** uniscono le regioni selezionate o le separano di nuovo ([sezione 6.15](#k6-15)).

### 6.5 Griglia e aggancio

{{Nella barra di trasporto, dopo gli interruttori a bilanciere dello zoom, c'è}{Nella fila inferiore della barra di trasporto c'è}} il pulsante della griglia. Mostra il valore della griglia: **FRM** per un fotogramma, **SEC** per un secondo, **10 S** per dieci secondi, **MIN** per un minuto. Se la griglia è attiva, la scritta è blu, altrimenti grigia. Un clic apre il menu:

| Voce                                              | Effetto |
|---------------------------------------------------|---------|
| Aggancia                                          | Griglia attiva o disattiva |
| 1 fotogramma (25), 1 secondo, 10 secondi, 1 minuto | Valore della griglia. Spostamento, trim, intervalli di tempo, testina, marker, dissolvenze e punti della curva si agganciano a questo valore. Il numero dopo “fotogramma” è il frame rate del progetto. La scelta di un valore attiva contemporaneamente la griglia.                               |
| Aggancia a regioni e marker                       | La calamita: bordi delle regioni, marker, limiti dell'intervallo e testina attirano quando sono vicini, anche con la griglia disattiva.            |
| Griglia relativa (mantieni lo scarto dalla griglia) | Spostando una regione, questa avanza a passi di griglia e mantiene il suo scarto dalla griglia. |

Di fabbrica la griglia è disattiva e la calamita attiva. Con il tasto Alt premuto trascini liberamente. Con lo stretch è il contrario: il bordo si muove liberamente e con Alt si aggancia. Se un take ha un punto di sincro, spostandolo si aggancia il punto di sincro e non l'inizio del take. L'impostazione viene salvata con il progetto; i progetti delle versioni precedenti si comportano come prima.

### 6.6 Posizionare, bloccare la posizione, punto di sincro e ora originale

**Posizionare:** con un clic destro sul take e **Posiziona...** oppure con Modifica \> **Posiziona...** apri la finestra “Posiziona regione”. In **Inizio** inserisci la nuova posizione nel formato del contatore di posizione e conferma con **OK**. Se il take ha un punto di sincro, c'è in più il campo **Punto di sincro**. Se modifichi questo campo, il punto di sincro si trova poi al tempo inserito. Il take posizionato sovrascrive ciò che si trova sotto nella nuova posizione.

**Ora originale (timestamp BWF):** un file WAV o BWF importato con timestamp ricorda l'ora del giorno in cui è stato registrato il suo primo campione. Il file viene comunque collocato come prima alla testina.

- La finestra “Posiziona regione” mostra allora “Timestamp originale:” con l'ora. Il pulsante **Ora originale** sposta lì il take.
- Nel menu del clic destro sul take compare **Sposta al timestamp originale**.
- La posizione viene calcolata dal timecode iniziale del progetto (pulsante **PROGETTO...**, [sezione 15.3](#k15-3)). Se il timestamp è precedente all'inizio del progetto, l'app segnala “Il timestamp originale si trova prima dell'inizio del progetto.” e la voce è grigia.

**Blocca posizione:** **Blocca posizione** nel menu del clic destro o nel menu Modifica blocca la posizione temporale del take. Davanti al nome compare un lucchetto. Un take bloccato non si può trascinare, né spostare con i tasti freccia, né posizionare, né spostare all'ora originale. Elimina e chiudi lo spazio, Inserisci tempo e Reconform non vengono eseguiti finché dovrebbero spostarsi take bloccati. Un nuovo clic su **Blocca posizione** toglie il blocco. Se sono selezionati più take e uno di essi è libero, il comando nel menu Modifica li blocca tutti. Se sono tutti bloccati, li sblocca tutti.

**Punto di sincro:** il punto di sincro segna un punto preciso nel take, per esempio l'attacco di una parola. Impostalo con un clic destro nel punto desiderato e **Imposta qui il punto di sincro** oppure con Modifica \> **Imposta il punto di sincro alla testina**. Nel secondo caso la testina deve trovarsi nel take. Il punto di sincro appare come una linea verticale con un triangolo sul bordo superiore. Resta nel suo punto dell'audio anche se fai il trim del take. Puoi rimuoverlo con un clic destro e **Rimuovi il punto di sincro**.

Posizionamento, blocco e punto di sincro si possono annullare e vengono salvati con il progetto.

### 6.7 Dissolvenze e dissolvenze incrociate

{{- **Tasto F:** seleziona un'area all'inizio o alla fine di un take e premi F. Si crea una dissolvenza. Se la selezione si trova sul confine tra due take, si crea una dissolvenza incrociata.}{- **Sul take:** tocca il take e trascina verso l'interno il punto rotondo accanto al bordo. Si crea una dissolvenza.
- **Da una selezione:** seleziona un'area all'inizio o alla fine di un take, tieni premuto il dito su di essa e scegli **Dissolvenza / Dissolvenza incrociata (F)**. Se la selezione si trova sul confine tra due take, si crea una dissolvenza incrociata.}}
- **Sovrapposizione:** se trascini un take sopra un altro, sulla sovrapposizione si crea automaticamente una dissolvenza incrociata. Se si trova interamente all'interno di un altro take, entrambi i bordi ricevono una dissolvenza incrociata di 50 ms. Disattivi questa funzione in Impostazioni \> Dissolvenza incrociata in sovrapposizione. Il take trascinato sovrascrive allora quello sottostante.
{{- Cambi la lunghezza di una dissolvenza incrociata trascinando i bordi del suo riquadro.}{- Per cambiare la lunghezza di una dissolvenza incrociata tocca uno dei due take e poi trascina i bordi del suo riquadro.}}
- **Forma della dissolvenza:** se un take ha una dissolvenza, con un clic destro scegli la curva in **Forma della dissolvenza in entrata** o **Forma della dissolvenza in uscita**: **Standard**, **Lineare**, **Potenza costante**, **Esponenziale** o **Logaritmica**. In una dissolvenza incrociata la forma vale per entrambi i lati. Riproduzione ed esportazione usano la stessa forma, e la timeline la disegna così.

### 6.8 Clip gain

{{In basso a sinistra in ogni take c'è un piccolo controllo. Trascinandolo verso l'alto o verso il basso alzi o abbassi il volume dell'intero take, con Shift a passi fini. Un doppio clic azzera la correzione.}{Tocca il take e poi il tasto con il valore in dB. Nella finestra che si apre alzi o abbassi il volume dell'intero take oppure azzeri la correzione.}}

{{Sulla linea di clip gain nel take imposti dei punti con un clic,}{Con **Modifica la linea** nella stessa finestra sblocchi la linea di clip gain: imposti dei punti con un tocco,}} li trascini al livello desiderato e li elimini con un doppio clic. Così puoi alzare o abbassare il volume di singole parole. La linea di AUTO MIX e la tua correzione si sovrappongono come due livelli. Con un clic destro sul take, **Reimposta correzione clip gain** reimposta la tua correzione, **Rimuovi clip gain AUTO MIX** rimuove il livello di AUTO MIX.

**Normalizzare il clip gain:** con un clic destro e **Normalizza clip gain...** porti un take a un valore obiettivo.

1.  Scegli il **Metodo**: **Picco (dBFS)** o **Loudness (LUFS)**.
2.  In **Obiettivo** inserisci il valore tra -60 e 0. Vengono proposti -1 dBFS o -23 LUFS. In seguito la finestra propone l'ultimo valore usato.
3.  Se il take cliccato fa parte di una selezione di più take, il comando agisce su tutti. In **Modalità** scegli allora **Ogni regione singolarmente** o **Tutte le regioni insieme**. Insieme modifica tutti i take della stessa quantità, il loro rapporto di volume resta invariato.
4.  Conferma con **OK**.

Il take viene misurato come suona prima del channel strip e del fader, quindi compresa la linea di clip gain. Le dissolvenze non contano. Il risultato viene scritto come tua correzione, appare poi sul controllo e si può annullare o rimuovere con **Reimposta correzione clip gain**. AUTO MIX la lascia invariata. I take muti o troppo corti per una misura di loudness vengono saltati. Se il margine della linea di clip gain non basta, l'app segnala “limitato dall'intervallo del clip gain”.

Il menu compare solo nella vista forma d'onda della traccia. Nella vista Volume il clic destro offre solo il ripristino dell'automazione.

### 6.9 Duplicare, nascondere e disattivare tracce, altezza traccia

I seguenti comandi si trovano con un clic destro sull'intestazione della traccia.

- **Duplica traccia** crea direttamente sotto la traccia una copia con tutte le impostazioni e tutti i take. La copia ha lo stesso nome dell'originale con “.dup” alla fine. L'elenco dei take non viene copiato.
- **Disattiva** rende muta la traccia in riproduzione, nell'esportazione e in AUTO MIX. La traccia viene scurita e porta la scritta “DISATTIVATA”. Una traccia disattivata non può essere armata. **Attiva** annulla l'operazione. Entrambe le cose si possono annullare anche {{con Cmd+Z}{con Annulla}}.
- **Nascondi traccia** toglie la traccia dalla timeline. La traccia continua a suonare. Sotto la traccia precedente una linea blu indica che lì c'è una traccia nascosta. **Mostra tutte le tracce** le mostra di nuovo. Tra parentesi è indicato quante tracce sono nascoste.
- **Altezza traccia** imposta l'altezza di questa sola traccia: **Piccola**, **Media**, **Grande** o **Molto grande**. **Altezza comune** segue di nuovo l'altezza di tutte le tracce ([sezione 6.10](#k6-10)).

Nascondere e cambiare l'altezza modificano solo la vista e non sono passi di annullamento. Tutte e quattro le impostazioni vengono salvate con il progetto.

### 6.10 Zoom e vista

| Funzione                    | Comando                                                                              |
|-----------------------------|--------------------------------------------------------------------------------------|
{{| Zoom dell'asse temporale    | Interruttore a bilanciere a sinistra nella barra di trasporto, Cmd+= e Cmd+Meno, Cmd+rotella del mouse |
| Mostrare l'intero progetto  | Tasto 0                                                                              |
| Zoom sulla selezione        | Tasto Z                                                                              |
| Altezza di tutte le tracce  | Secondo interruttore a bilanciere, Control+Alt+freccia su/giù, Alt+rotella del mouse |
| Altezza di una traccia      | Clic destro sull'intestazione della traccia, Altezza traccia                         |
| Ingrandire la forma d'onda  | Cmd+Alt+freccia su/giù, Shift+Alt+rotella del mouse                                  |
| All'inizio, alla fine       | Return, Fine                                                                         |
| Avvolgere                   | Virgola, punto (1 secondo ciascuno)                                                  |

}{| Zoom dell'asse temporale    | Avvicinare o allontanare due dita in orizzontale (tastiera: Cmd+= e Cmd+Meno)        |
| Mostrare l'intero progetto  | Vista \> Adatta tutto il progetto (tastiera: 0)                                      |
| Zoom sulla selezione        | Vista \> Zoom sulla selezione (tastiera: Z)                                          |
| Altezza di tutte le tracce  | Avvicinare o allontanare due dita in verticale                                       |
| Altezza di una traccia      | Tocco prolungato sull'intestazione della traccia, Altezza traccia                    |
| Scorrere                    | Spostare con due dita                                                                |
| All'inizio, alla fine       | Tasti \|\<\< e \>\>\| nella barra di trasporto                                       |

**Più tracce a colpo d'occhio:** se trascini il separatore sopra la timeline fino in fondo, le tracce diventano più basse invece di uscire dallo schermo.

}}Sotto le tracce si trova per impostazione predefinita la corsia **Andamento della loudness**, che indica quanto è forte il mix finito nel corso del tempo ([sezione 12.12](#k12-12)).

### 6.11 Archivio media

**MEDIA** nella barra superiore apre l'archivio media (elenco media). Contiene tutto il materiale del progetto nei gruppi IMPORTATO, AUDIO DEL VIDEO, REGISTRAZIONI e INUTILIZZATI.

- **IMPORT** {{porta i file nell'archivio}{porta un file nell'archivio}}, ma non ancora su una traccia. I formati possibili sono WAV, BWF, AIFF, FLAC, OGG, MP3, M4A, AAC e CAF. I file importati mantengono il loro nome originale.
- **Preascolto:** {{lascia il puntatore del mouse per un attimo su una riga oppure usa i tasti freccia. La barra spaziatrice avvia e ferma, Esc termina.}{tocca una riga. Un altro tocco ferma l'ascolto.}}
- **Posizionare:** un doppio clic colloca il file alla testina sulla traccia selezionata. {{In alternativa trascina il file nella timeline.}{Oppure trascina il file con il dito di lato e poi su una traccia. Scorrendo in verticale si scorre l'elenco.}}
- Le regioni sono elencate con un rientro sotto il loro file. Un clic mostra la regione nella timeline, trascinando viene posizionata solo questa regione.
- **Con il clic destro:** Importa nella traccia selezionata,{{ Mostra nel Finder,}{}} Rimuovi dall'elenco media, Rimuovi inutilizzati.

**Raccoglitore 1-9 e preferiti:** {{Cmd+Alt+1-9 (anche Modifica \> **Riponi la selezione nel raccoglitore**) ripone}{Modifica \> **Riponi la selezione nel raccoglitore** (tastiera: Cmd+Alt+1-9) ripone}} la selezione della timeline come copia nel raccoglitore 1-9, esattamente come copiare: una regione, più regioni o un intervallo su più tracce. L'originale resta, e anche gli appunti. I raccoglitori sono in cima all'archivio media. Un doppio clic inserisce la voce alla testina a partire dalla traccia selezionata e segue il pulsante **SHUFFLE** come incollare; annulla la ritira in un passo. Clic destro: Inserisci alla testina, Rinomina, Aggiungi ai preferiti, Rimuovi dal raccoglitore. Un clic destro sull'intestazione rinomina il gruppo. Viene salvato solo l'estratto, con nome, livello, dissolvenze, correzione del clip gain e testo, nel progetto. I **PREFERITI** sono disponibili in ogni progetto; un preferito rimosso porta con sé i suoi file. Le voci del raccoglitore non si trascinano nella timeline.

Anche senza l'archivio puoi procedere così: {{seleziona la traccia e premi il tasto I. Il file scelto viene inserito alla testina.}{tocca **IMPORT** nell'intestazione della traccia. Il file scelto viene inserito su questa traccia alla testina.}}

### 6.12 Cercare i canali del registratore da campo

Nei reportage e nei documentari spesso un registratore da campo registra accanto alla videocamera, per esempio radiomicrofoni e microfono su asta come BWF multicanale. voyzSESSION PRO trova i canali che appartengono a un take tramite il timestamp BWF e li crea come tracce proprie.

1.  Fai clic destro sul take e scegli **Cerca canali del registratore da campo...**. La voce compare solo per i take con timestamp BWF ([sezione 6.6](#k6-6)). Per i take con stretch è grigia.
2.  Nella finestra “Scegli la cartella con i file del registratore da campo” indica la cartella. L'app la esamina in background insieme alle sottocartelle. La ricerca si può interrompere.
3.  Vengono trovati i file WAV e BWF il cui tempo di registrazione copre almeno metà del take. La finestra “Canali del registratore da campo” mostra per ogni file il nome con nastro, scena e take, sotto per ogni canale una casella con il nome del canale preso dal file. Se manca un nome, compare “File canale 1” ecc.
4.  Seleziona i canali desiderati e fai clic su **Crea tracce**.

Ogni canale scelto diventa una traccia mono direttamente sotto la traccia del take. La sua regione copre esattamente il periodo del take ed è allineata al campione. L'audio viene salvato con il progetto. L'intera operazione è un singolo passo di annullamento. I file con una frequenza di campionamento diversa da quella del progetto vengono esclusi con un messaggio. Se l'app non trova un file adatto, segnala “Nessun file del registratore da campo copre questa regione”.

### 6.13 Reconform: adattare il progetto a un montaggio modificato

Se il montaggio video cambia dopo che hai già registrato, Reconform adatta il progetto alla nuova versione. Per farlo ti serve la EDL video della vecchia e della nuova versione in formato CMX3600.

1.  Scegli File \> **Reconform...**.
2.  Scegli prima la vecchia EDL video, poi quella nuova.
3.  La finestra “Reconform” riassume le modifiche: quanti eventi video hanno le due versioni, quanti segmenti si spostano e quanti di questi cambiano ordine, quanto è stato rimosso dal montaggio e quanti punti sono nuovi.
4.  Fai clic su **Applica** oppure chiudi senza modifiche con **Annulla**.

L'abbinamento avviene tramite il materiale sorgente: nastro, nome della clip e timecode sorgente. Scene accorciate, allungate, eliminate, inserite e riordinate vengono quindi trattate allo stesso modo.

- Take, automazione di tutte le tracce e dei bus, marker e capitoli si spostano con la loro immagine nella nuova posizione.
- I take che si trovano su un punto di taglio modificato vengono divisi lì.
- Il materiale nei segmenti rimossi dal montaggio viene rimosso.
- Ogni nuovo punto del montaggio riceve un marker “Nuovo nel montaggio”. Lì bisogna registrare di nuovo.
- L'audio del montaggio, cioè l'audio del video e le tracce del file video, non viene spostato. Carica poi la nuova versione del video: il suo audio viene recuperato di nuovo.

Al termine l'app indica quante regioni sono state spostate, divise e rimosse e quanti marker sono nuovi. Reconform è un singolo passo di annullamento.

Requisiti: timecode iniziale e frame rate del progetto corrispondono alla EDL (pulsante **PROGETTO...**). Se i tempi non corrispondono, l'app segnala “I tempi della EDL non corrispondono al timecode iniziale del progetto - controllalo nella finestra del progetto”. Se ci sono take con posizione bloccata d'intralcio, Reconform si interrompe con un messaggio. Durante una registrazione o il salvataggio Reconform non è possibile.{{ Un file AAF come ingresso non è ancora supportato.}{}}

### 6.14 Coprire passaggi con un bip e camuffare la voce

Singole parole o interi passaggi si possono sostituire con un bip o riprodurre con una voce camuffata. L'app taglia il passaggio e mette una nuova regione al suo posto. Durata e posizione restano uguali. {{Cmd+Z annulla il passo.}{Annulla riporta allo stato precedente.}}

1.  Seleziona il passaggio: parole nell'editor dello script, un intervallo di tempo oppure uno o più take nella timeline.
2.  Scegli **Copri con bip** o **Camuffa la voce** con il clic destro. Per una selezione nella timeline, gli stessi comandi sono nel menu **Modifica**.

**Camuffa la voce** offre sei timbri: **Più grave**, **Più acuta**, **Intensa**, **Due voci**, **Robot** e **Sussurro**.

**Copri parole con bip...** cerca parole nella trascrizione. Inseriscine una o più, separate da virgole. L'elenco mostra tutte le occorrenze con il tempo e il contesto; un clic su una riga porta a quel punto. Le parole intere sono selezionate, le parti di parola no. Solo il pulsante in basso a destra sostituisce i passaggi selezionati. Il comando richiede una trascrizione ([sezione 5.2](#k5-2)).

Nella trascrizione un passaggio coperto appare come `[Beep]`, anche nei sottotitoli e nei testi esportati.{{ In AAF e AES31 il passaggio sostituito è silenzioso nel file audio allegato.}{}}

Tieni presenti due punti se un passaggio deve restare segreto:

- La registrazione originale resta nella cartella del progetto. In questo caso consegna l'esportazione, non il progetto.
- Una voce camuffata è più difficile da riconoscere, ma non è anonima. Modo di parlare, accento e scelta delle parole restano.

### 6.15 Preascoltare il taglio e raggruppare regioni

**Preascolta il taglio:** seleziona ciò che vuoi tagliare: un intervallo di tempo sulle tracce, oppure una o più regioni. {{Premi **Alt+Spazio** o scegli Modifica \> **Preascolta il taglio**.}{Scegli Modifica \> **Preascolta il taglio** (tastiera: Alt+Spazio).}} La riproduzione parte il tempo PRE prima dell'intervallo ([sezione 4.2](#k4-2)), lo salta e continua finché non la fermi. Tutte le tracce saltano. Senti come suona il taglio prima di farlo. Il progetto non cambia. Se la riproduzione è già in corso, riparte prima dell'intervallo.

**Raggruppa regioni:** seleziona almeno due regioni, anche su tracce diverse {{(Cmd+clic), e premi **Cmd+G** o scegli Modifica \> **Raggruppa regioni**.}{(con una tastiera collegata: tieni premuto Cmd e toccale), e scegli Modifica \> **Raggruppa regioni** (tastiera: Cmd+G).}} Davanti al nome di ogni regione del gruppo compaiono due anelli di catena. Un clic su una regione del gruppo seleziona tutto il gruppo. Agiscono allora su tutte le regioni del gruppo:

- Spostare, copiare, incollare, duplicare (Cmd+D), eliminare, spostare a passi e posizionare
- Accorciare e allungare dal bordo, dissolvenze: tutte le regioni cambiano della stessa quantità
- Stretch: se abiliti lo stretch su una regione e ne trascini il bordo, tutto il gruppo si allunga o si accorcia nella stessa proporzione. Il bordo opposto del gruppo resta fermo.
- Dividere (Cmd+E): vengono divise tutte le regioni sotto la testina. Ciò che sta a destra del taglio forma un gruppo a sé.
- Bloccare la posizione e silenziare (M)

Una copia incollata o duplicata di un gruppo è di nuovo un gruppo. {{**Cmd+Shift+G** o Modifica \> **Separa il gruppo**}{Modifica \> **Separa il gruppo** (tastiera: Cmd+Shift+G)}} scioglie il gruppo della selezione. Raggruppare e separare si possono annullare e vengono salvati con il progetto.

## 7 Modalità Assist e AUTO MIX

In modalità Assist il mix lo fa l'app. {{**AUTO MIX** (o Cmd+M) elabora}{**AUTO MIX** elabora}} la voce, abbassa musica e ambiente sotto il parlato e porta il mix alla loudness del profilo scelto. Dopo l'avvio è attiva la modalità Assist.

### 7.1 Preparazione: profilo, stile di mix e ruoli

In **PROGETTO...** \> Profilo di loudness stabilisci per quale norma consegni. Il profilo determina solo la consegna: la loudness obiettivo, il picco massimo ammesso (true peak) e la normalizzazione. Come suona il mix lo determina lo stile di mix (vedi sotto).

| Gruppo    | Profilo                  | Loudness                      | True Peak        |
|-----------|--------------------------|-------------------------------|------------------|
| TV/Radio  | EBU/ARD-ZDF              | -23 LUFS                      | -1 dBTP          |
| TV/Radio  | ATSC A/85 (USA)          | -24 LUFS                      | -2 dBTP          |
| TV/Radio  | ARIB TR-B32 (Giappone)   | -24 LUFS                      | -1 dBTP          |
| TV/Radio  | OP-59 (Australia)        | -24 LUFS                      | -2 dBTP          |
| TV/Radio  | CST-RT-040 (Francia)     | -23 LUFS                      | -3 dBTP          |
| Streaming | Podcast                  | -16 LUFS                      | -1 dBTP          |
| Streaming | YouTube                  | -14 LUFS                      | -1 dBTP          |
| Altro     | Audiolibro               | -18 LUFS                      | -3 dBTP          |
| Altro     | Studio 0 dB              | nessun obiettivo di loudness  | picco a 0 dBTP   |

**Stile di mix:** stabilisce come AUTO MIX bilancia le tracce, indipendentemente dal profilo di loudness. Lo scegli con il tasto accanto ad **AUTO MIX** nella barra di trasporto o in **PROGETTO...** nella riga **Stile di mix**. Un cambio si può annullare.

| Stile di mix             | Tasto nella barra |
|--------------------------|-------------------|
| Servizio / magazine      | SERVIZIO          |
| Trailer / promo          | TRAILER           |
| Documentario             | DOC               |
| Sport / telecronaca      | SPORT             |
| Podcast / talk           | PODCAST           |
| Audiolibro / radiodramma | AUDIOLIBRO        |

L'impostazione predefinita è **Servizio / magazine**. Lo stile di mix imposta i valori di partenza, per esempio quanto il tappeto sta sotto la voce. Con **Trailer / promo** musica ed effetti guidano il mix e la voce sta sopra a distanza più ravvicinata. Se lo stile di mix è ancora quello predefinito, il profilo di loudness Podcast lo imposta su **Podcast / talk** e l'app lo segnala. Se poi passi a un altro profilo, lo stile di mix torna indietro, a meno che tu non l'abbia scelto di persona.

Con **Servizio / magazine**, **Podcast / talk** e **Trailer / promo** AUTO MIX abbassa musica e ambiente sotto la voce e la presa diretta in due modi. Una curva di volume riduce il livello e bande EQ dinamiche abbassano inoltre la gamma di frequenze della voce. I bassi scendono quindi meno dei medi. Le bande ascoltano il bus AUX “Key voce”, che AUTO MIX crea a questo scopo ([sezione 8.6](#k8-6)). Con gli altri stili di mix agisce solo la curva di volume.

**Stile di mix personale:** se uno stile di mix va bene nel complesso, ma dopo ogni AUTO MIX correggi sempre gli stessi fader, salva questa correzione come stile di mix personale. Conserva solo i rapporti di livello tra i ruoli, non il suono: EQ, compressore e il resto dell'elaborazione continuano a venire dai ruoli e dallo stile di mix su cui si basa.

1. Scegli lo stile di mix più vicino a quello che vuoi e fai clic su **AUTO MIX**.
2. Sposta i fader finché il bilanciamento non è giusto, per esempio voce e presa diretta +2,5 dB, effetti -2 dB.
3. Fai clic sul tasto dello stile di mix e scegli **Salva come stile di mix personale...**. La finestra mostra per ogni ruolo la media dei suoi fader; lì puoi ancora cambiare i valori. Inserisci un nome e fai clic su **Salva**.

In modalità Assist i fader tornano poi indietro di quel valore, di solito a 0: quella parte ora sta nello stile di mix e AUTO MIX la applica. In modalità Manual i fader restano dove sono; lo stile di mix personale ha effetto al prossimo AUTO MIX in modalità Assist.

Gli stili di mix personali compaiono sotto **Stili di mix personali** nell'elenco del tasto accanto ad **AUTO MIX** e in **PROGETTO...** nella riga **Stile di mix**. Il tasto mostra allora il nome dello stile scelto. Il progetto salva una copia dei valori e quindi suona {{uguale anche su un altro computer.}{uguale anche su un altro dispositivo.}}{{ **Mostra stili di mix personali nel Finder** apre la cartella con i file; da lì puoi passarli a un altro computer o eliminarli.}{ **Elimina stile di mix personale** nello stesso menu rimuove di nuovo uno stile.}} Se salvi con un nome già esistente, l'app chiede se sostituirlo.

I progetti salvati con i precedenti profili Trailer, Documentario, Sport, Podcast o Audiolibro si aprono con il profilo di loudness e lo stile di mix corrispondenti.

Ogni traccia ha inoltre bisogno di un ruolo. Il ruolo comunica all'automatismo che cosa c'è sulla traccia. Scegli il ruolo con il tasto del ruolo nell'intestazione della traccia o nel mixer.

| Ruolo                     | Sigla | Livello rispetto alla voce | Elaborazione da parte dell'automatismo                                                  |
|---------------------------|-------|----------------------------|-----------------------------------------------------------------------------------------|
| Voce                      | VOCE  | Livello di riferimento     | La voce viene elaborata e livellata                                |
| Presa diretta             | PD    | stesso volume (0 LU)       | Viene bilanciata rispetto alla voce, con una propria catena vocale                      |
| Musica                    | MUS   | 4 LU più bassa             | Viene abbassata sotto la voce e la presa diretta                                        |
| Effetti                   | FX    | 4 LU più bassi             | Vengono abbassati                                                                       |
| Ambiente                  | AMB   | 14 LU più basso            | Viene abbassato                                                                         |
| Stadio                    | STAD  | 5 LU più basso             | I salti di livello vengono compensati, ma la traccia non viene mai abbassata            |
| Premix IT                 | IT    | circa 2 LU più basso       | Per un premix già pronto proveniente dal montaggio, si comporta come “Nessun ruolo”                 |
| Nessun ruolo              | RUOLO | circa 2 LU più basso       | Viene abbassata sotto la voce e la presa diretta, senza elaborazione del suono       |

Le nuove tracce hanno il ruolo Voce. Una traccia contributi mono diventa traccia voce con la voce di menu “Voce - rendi questa una traccia voce”. Senza traccia voce guida la presa diretta: musica e ambiente vengono allora abbassati sotto di essa. Dove non c'è musica, l'ambiente sta un po' più alto.

### 7.2 Avviare AUTO MIX

1.  Deve esserci almeno una registrazione e il Solo non deve essere attivo.
{{2.  Premi **AUTO MIX** a destra nella barra di trasporto o Cmd+M.}{2.  Tocca **AUTO MIX** a destra nella barra di trasporto. Senza abbonamento si apre la pagina **Abbonamento** ([sezione 1.4](#k1-4)).}}
3.  Una finestra di avanzamento mostra i singoli passaggi: preparazione, preparazione voce, compressione e livello, timbro voce, tappeto e ducking, loudness. Con **Annulla** interrompi l'operazione in qualsiasi momento.
4.  Poi riproduci il mix finito con **PLAY**.

Prima del calcolo, in modalità Assist l'app porta a 0 dB i fader di tutte le tracce, dei gruppi e dei VCA. Si può annullare. Se sulle tracce contributi hai già impostato punti di automazione propri, l'app chiede: **Ricalcola**, **Mantieni i miei** o **Annulla**.

**AUTO MIX** non parte durante una registrazione (“Non durante la registrazione.”), con il Solo attivo (“Disattiva **SOLO** prima dell'AUTO MIX.”) e in modalità Manual. In modalità Manual normalizza invece l'esportazione.

### 7.3 Risultato di AUTO MIX

Tutte le decisioni dell'automatismo si possono vedere e modificare:

- **Linea di clip gain della voce:** il volume del parlato viene livellato tramite una linea sul take, entro un intervallo fino a 9 dB in su o in giù. La tua correzione si sovrappone come secondo livello.
- **Ducking come automazione del volume:** l'abbassamento di musica e ambiente sotto il parlato si trova come curva nell'automazione del volume della rispettiva traccia.
- **Valori nel channel strip:** EQ, compressore, de-esser e gli altri moduli sono impostati con i valori calcolati. Clic destro su un tasto \> **Visualizza...** mostra il modulo bloccato con questi valori.

Musica, effetti, ambiente e presa diretta hanno ciascuno una propria protezione dei picchi. Interviene solo se altrimenti il file finito supererebbe il limite di true peak del profilo. Un colpo forte nella musica quindi non abbassa più l'intero tappeto.

Se **AUTO MIX** è illuminato in blu, il mix salvato non corrisponde più al progetto, per esempio dopo una nuova registrazione o un taglio. In questo caso premi di nuovo il pulsante.

Dopo un aggiornamento dell'app, **AUTO MIX** può illuminarsi in blu anche in un progetto non modificato, perché il calcolo è cambiato. In questo caso premi di nuovo il pulsante.

### 7.4 Possibilità di regolazione in modalità Assist

- I fader delle tracce si possono muovere. I fader del gruppo VOICE e del master sono fissi in modalità Assist (indicazione **FIXED**).
- I tasti nel channel strip si limitano ad attivare e disattivare i moduli. L'impostazione dei moduli la gestisce l'automatismo.
{{- Gli slot insert per i plug-in sono visibili, ma attivi solo in modalità Manual.
}{}}- Uscite, send, gruppi e bus AUX si possono vedere, ma si modificano solo in modalità Manual.

Chi vuole fare il mix da sé passa con **MANUAL** alla modalità Manual. Il mix di AUTO MIX viene ripreso integralmente come punto di partenza ([capitolo 8](#k8)).

## 8 Modalità Manual: mixer, channel strip, gruppi, master

In modalità Manual voyzSESSION PRO è una DAW completa e fai il mix da te. L'app non modifica alcun fader, l'ascolto avviene senza elaborazioni aggiuntive e l'esportazione scrive nel file esattamente ciò che senti.

### 8.1 Passare alla modalità Manual

Nella barra di trasporto fai clic su **MANUAL**. Il passaggio funziona anche durante la riproduzione e avviene con una dissolvenza, senza clic.

Procedura abituale: registra in modalità Assist ed esegui **AUTO MIX**, poi passa alla modalità Manual. Channel strip, moduli, linee di livello e ducking vengono ripresi così come suonavano l'ultima volta. Poi correggi i punti che vuoi diversi.

| Funzione                       | Assist                             | Manual                                                       |
|--------------------------------|------------------------------------|--------------------------------------------------------------|
| Pulsante AUTO MIX              | visibile                           | nascosto                                                     |
| Tasti nel channel strip        | solo on/off                        | on/off, apre il modulo per la modifica                       |
{{| Slot insert (plug-in)          | visibili, inattivi                 | attivi                                                       |
}{}}| Automazione                    | off (indicazione AUTO in grigio)   | Read, Touch, Latch, Write, Trim                              |
| Fader VOICE e master           | fissi (indicazione FIXED)          | liberi                                                       |
| Uscite, send, gruppi, AUX      | visualizzare                       | modificare                                                   |
{{| Polarità (Ø) e BYP             | visibili, non utilizzabili         | utilizzabili }{| Polarità (Ø)                   | visibile, non utilizzabile         | utilizzabile }}                                                |
| Saturate e riverbero           | non udibili                        | udibili                                                      |
| Normalizzazione                | sempre, tramite AUTO MIX           | solo con la spunta “Normalizza” nella finestra di esportazione |

Se il mix in modalità Manual va in clipping, un limitatore sull'uscita protegge l'udito. L'app segnala allora che l'esportazione andrebbe in clipping. In questo caso abbassa il fader del master o, all'esportazione, metti la spunta “Normalizza”.

### 8.2 Mixer

Apri il mixer con **MIXER** nella barra superiore.{{}{ Fa parte dell'abbonamento ([sezione 1.4](#k1-4)).}} Da sinistra a destra ci sono le tracce, i gruppi (prima VOICE e IT, poi i tuoi), i bus AUX e i VCA. Quest'area si può scorrere lateralmente. {{A destra stanno fissi il master e il channel strip CUE.}{A destra sta fisso il master.

Sopra i channel strip ci sono interruttori per le loro zone: **DSP**, **SEND**, **INGRESSO / USCITA**, **AUTOMATION**, **PAN** e **LINK / VCA**. Per impostazione predefinita ingresso / uscita e Link / VCA sono nascosti. Meno zone mostri, più grandi diventano i channel strip.}}

Ogni traccia ha un channel strip con le seguenti zone, dall'alto in basso:

1.  **Tasti DSP:** i nove moduli audio integrati ([capitolo 9](#k9))
2.  **INGRESSO:** ingresso dell'interfaccia. A destra nel titolo c'è il tasto **Ø** per la polarità.
{{3.  **INSERTS:** cinque slot per plug-in ([capitolo 10](#k10)). A destra nel titolo c'è il tasto **BYP**.
4.  **SENDS:** cinque slot per send verso bus AUX ([sezione 8.5](#k8-5))
5.  **USCITA:**}{3.  **SENDS:** tre slot per send verso bus AUX ([sezione 8.5](#k8-5))
4.  **USCITA:**}} destinazione della traccia, selezionabile con un clic ([sezione 8.4](#k8-4))
6.  Modalità di automazione ([capitolo 11](#k11))
7.  **PAN:** posizione nell'immagine stereo, sulle tracce stereo **BAL**
8.  **LINK** e **VCA** ([sezione 8.7](#k8-7))
9.  Fader con misuratore di livello, intervallo da meno infinito a +12 dB. Il fader usa tutta l'altezza libera della finestra.
10. **S**, **M**, tasto di registrazione e **I:** solo, mute, armamento per la registrazione, ascolto dell'ingresso
11. Ruolo e nome

In entrambe le modalità il fader agisce dopo {{i moduli audio e i plug-in della traccia}{i moduli audio della traccia}}.

- **Ø** inverte la polarità della traccia. È il primo stadio del channel strip, prima ancora della riduzione del rumore. Si può commutare solo in modalità Manual.
{{- **BYP** esclude in una volta sola tutti i plug-in del channel strip. Un altro clic li riattiva. Il tasto si può usare solo in modalità Manual e solo se è caricato un plug-in.
}{}}- **I** corrisponde al tasto I nell'intestazione della traccia ([sezione 4.1](#k4-1)).{{ Alt+clic agisce su tutte le tracce.}{}}
- {{**Protezione solo:** Cmd+clic su **S**.}{**Protezione solo** (con una tastiera collegata): tieni premuto Cmd e tocca **S**.}} Gli altri solo non silenziano più questa traccia. Il tasto mostra (S).
- {{**Protezione registrazione:** Cmd+clic sul tasto di registrazione. La traccia non può più essere armata, nemmeno con Alt+clic, dall'intestazione della traccia o dalla superficie di controllo.}{**Protezione registrazione** (con una tastiera collegata): tieni premuto Cmd e tocca il tasto di registrazione. La traccia non può più essere armata, nemmeno dall'intestazione della traccia.}} Il tasto mostra il suo simbolo tra parentesi.
- **Ruolo:** un clic sul ruolo in basso nel channel strip lo cambia, come nell'intestazione della traccia.

Polarità, protezione solo e protezione registrazione si possono annullare e vengono salvate con il progetto.

Con un clic destro su un channel strip o su un punto libero del mixer raggiungi:

- **Vista channel strip:** mostra o nasconde zone in tutti i channel strip. Puoi scegliere tra {{Tasti DSP, Insert, Send}{Tasti DSP, Send}}, Ingresso / uscita, Modalità automazione, Pan e Link / VCA.
- **Tipi di canale visibili:** mostra o nasconde singolarmente tracce, gruppi, {{AUX, VCA e master e cue}{AUX, VCA e master}}. **Mostra tutto** mostra di nuovo tutto. I channel strip nascosti continuano ad agire.
- **I membri del VCA seguono il VCA** ([sezione 8.7](#k8-7))

L'app ricorda queste impostazioni per tutti i progetti. Nel menu contestuale di un channel strip unisci anche due tracce mono in una traccia stereo o le dividi di nuovo.

Accanto al fader una barra color ciano mostra la riduzione di livello (gain reduction) del compressore, con tacche a 6 e 12 dB.

### 8.3 Tasti DSP

Ogni channel strip ha una griglia di nove tasti. Nel senso di lettura corrisponde all'ordine nel percorso del segnale:

|                          |                          |                          |
|--------------------------|--------------------------|--------------------------|
| REPR Restauro         | NR Riduzione del rumore  | EQ Equalizzatore         |
| TAME Risonanza           | DES De-esser             | CMP Compressore          |
| BRTH De-Breath           | SAT Saturate             | REV Riverbero            |

- L'attivazione apre il modulo, la disattivazione lo chiude. Se un modulo è già attivo, il primo clic apre solo la finestra.
- **Cambiare l'ordine:** EQ, TAME, DES, CMP, BRTH e SAT si possono trascinare in un'altra posizione{{ come gli insert.}{.}} Un asterisco blu indica che l'ordine è stato modificato. Clic destro \> Ordine standard lo ripristina. REPR e NR stanno fissi all'inizio, REV fisso alla fine. Questi tasti portano un piccolo punto.
- Un tasto grigio con l'avviso “Solo in modalità Manual” agisce solo in modalità Manual.

Le tracce contributi (musica, ambiente, presa diretta ecc.) hanno la stessa griglia. Tutti e nove i moduli si possono attivare su ogni traccia, anche con i ruoli “Nessun ruolo” e “Premix IT”. Su ogni traccia SAT e REV agiscono solo in modalità Manual. Sulle tracce contributi REPR contiene solo De-Click, non De-Plosive.

Il ruolo determina quali moduli sono attivi nell'impostazione predefinita in modalità Assist:

- Con “Nessun ruolo” e “Premix IT” tutti i moduli sono disattivati. Neanche l'AUTO MIX ne attiva alcuno.
- **DES** è attivo solo sulle tracce voce e presa diretta, **BRTH** solo sulle tracce voce.
- Il **de-esser** si può attivare su qualsiasi traccia. Al di fuori della voce parte con ALLROUND, perché SINGLE VOCAL reagisce solo alle sibilanti di una voce ([sezione 9.5](#k9-5)).
- **NR** è disattivato su ogni traccia.

**Cambiare ruolo:** quando una traccia contributi riceve un altro ruolo, in modalità Assist EQ, CMP e DES assumono l'impostazione predefinita del nuovo ruolo. Un tasto che hai commutato tu resta com'è. Se passi da un altro ruolo a “Nessun ruolo” o “Premix IT”, EQ, TAME, DES e CMP vengono sempre disattivati. In modalità Manual i tasti restano come sono quando cambi ruolo. Quando una traccia contributi diventa una traccia voce o viceversa, i moduli ripartono dall'impostazione predefinita in entrambe le modalità; {{NR, REV, insert e send vengono mantenuti}{NR, REV e send vengono mantenuti}}.

### 8.4 Gruppi e uscite

Ogni traccia, ogni gruppo e ogni bus AUX ha un'uscita. Un gruppo raccoglie le tracce la cui uscita punta su di esso. Un bus AUX viene alimentato tramite send ([sezione 8.5](#k8-5)). Gruppi e bus AUX hanno lo stesso channel strip: fader, modalità di automazione, {{**S** e **M**, cinque slot insert, send,}{**S** e **M**, send,}} uscita, il campo **VCA** e una griglia con **EQ**, **TAME**, **CMP** e **REV**, attiva solo in modalità Manual.

**VOICE e IT:** un nuovo progetto ha due gruppi. In VOICE vanno le tracce voce, in IT tutte le altre tracce, cioè la colonna internazionale senza voce. Entrambi sono gruppi normali: si possono reindirizzare ed eliminare come qualsiasi altro. In modalità Assist il fader di VOICE è fisso (indicazione **FIXED**).

**Scegliere l'uscita di una traccia:** nel channel strip fai clic sul campo sotto **USCITA**, oppure nel menu contestuale dell'intestazione della traccia scegli **Uscita**. Puoi scegliere tra:

- **Master**
- ogni gruppo e ogni bus AUX
- **Nuovo gruppo** e **Nuovo AUX:** crea il bus e vi instrada la traccia
- **Nessuna uscita:** la traccia non entra nel mix.

Le destinazioni che creerebbero un anello di feedback sono bloccate e riportano l'indicazione “(creerebbe un anello di feedback)”. Se la traccia cliccata fa parte di più tracce selezionate, la scelta vale per tutte quelle selezionate. Così con **Nuovo gruppo** metti più tracce su un nuovo gruppo in un solo passo. Le uscite si cambiano solo in modalità Manual. In modalità Assist la prima voce **Modifica in Manual** passa alla modalità Manual. Ogni modifica si può annullare.

**Gruppo nel gruppo:** anche gruppi e bus AUX hanno un campo sotto **USCITA**. Con esso instradi un gruppo in un altro gruppo o in un bus AUX. Un bus con **Nessuna uscita** non suona nel mix.

**Ruolo e uscita:** una nuova traccia segue il gruppo del suo ruolo. Se cambi il ruolo di una traccia che andava nel gruppo del ruolo precedente, l'uscita passa al gruppo del nuovo ruolo. Un'uscita scelta diversamente resta invariata.

**S e M su gruppi e bus AUX:** **M** silenzia l'uscita e i send del bus. **S** mette il bus in solo. Le tracce e i bus che vi confluiscono restano udibili.

**Rinominare ed eliminare:** un clic sul nome di un channel strip di gruppo o AUX apre un menu con **Rinomina gruppo...** o **Rinomina AUX...** ed **Elimina gruppo** o **Elimina AUX**. L'eliminazione è possibile solo in modalità Manual. VOICE e IT si possono rinominare ed eliminare allo stesso modo. Se il bus è ancora in uso, una richiesta di conferma elenca le uscite, i send e i sidechain che puntano su di esso. Dopo l'eliminazione queste uscite sono su **Nessuna uscita**. Le tracce interessate sono quindi mute finché non scegli una nuova uscita. I send e i sidechain verso il bus vengono rimossi. Annulla (Cmd+Z) ripristina tutto, anche un gruppo VOICE o IT eliminato. Le nuove tracce di un ruolo il cui gruppo manca vanno sul master.

Un progetto può avere fino a 32 gruppi e bus AUX propri. VOICE e IT non vengono contati.

### 8.5 Bus AUX e send

Un send deriva una parte del segnale di una traccia verso un bus AUX, in aggiunta all'uscita. Un esempio tipico è un riverbero comune: più tracce inviano una quota a un bus AUX {{su cui si trova il riverbero, come **REV** o come plug-in.}{su cui è attivo il riverbero **REV**.}}

**Creare un send:** nella zona **SENDS** fai clic su uno slot vuoto. Il menu mostra i bus AUX e i tuoi gruppi, oltre a **Nuovo AUX**. Un nuovo bus AUX si chiama “AUX 1”, “AUX 2” ecc. e va sul master. Poi si apre la finestra del send. Un nuovo send parte da -inf, così il suono non cambia finché non lo alzi.

**Uso sullo slot:** lo slot mostra destinazione e livello. Una P davanti indica pre-fader. Trascinando verso l'alto o il basso cambi il livello. Sotto -60 dB il send passa a -inf.{{ Alt+clic lo porta a 0 dB, un clic apre la finestra del send.}{ Un tocco apre la finestra del send.}}

| Elemento             | Funzione                                                                                         |
|----------------------|--------------------------------------------------------------------------------------------------|
| Livello              | Da -inf a +12 dB, doppio clic imposta 0 dB                                                       |
| Pan                  | Posizione nell'immagine stereo della destinazione, solo se “Pan segue la traccia” è disattivato |
| Pre-fader            | Prelievo prima del fader della traccia. Disattivato nell'impostazione predefinita (dopo il fader). |
| Pan segue la traccia | Il send riprende il pan della traccia. Attivo nell'impostazione predefinita.                     |
| Send muto            | Silenzia il send                                                                                 |
| Destinazione...      | Sceglie un altro bus                                                                             |
| Rimuovi send         | Elimina il send                                                                                  |

Anche un send pre-fader tace quando la traccia è in mute. In modalità Assist la finestra mostra i valori bloccati, con il pulsante **Modifica in Manual**. Le modifiche ai send si possono annullare.

**Send sui bus:** anche gruppi e bus AUX {{hanno cinque slot send}{hanno slot send}}. La loro destinazione può essere qualsiasi altro gruppo e qualsiasi altro bus AUX, anche VOICE e IT.

### 8.6 Sidechain

Tramite un sidechain, {{un plug-in o una banda EQ reagisce}{una banda EQ reagisce}} a un segnale diverso dal proprio. Un esempio: la musica si abbassa solo quando qualcuno parla. La sorgente è sempre il segnale che entra in un bus AUX o in un tuo gruppo. Una procedura tipica:

1.  Sulla traccia voce crea un send con **Nuovo AUX** e alzalo.
2.  Imposta l'uscita del nuovo bus AUX su **Nessuna uscita**. Così non suona nel mix e serve solo come sorgente.
3.  {{Nel plug-in o nella banda EQ}{Nella banda EQ}} della traccia musicale scegli questo bus AUX come sidechain.

{{**Plug-in:** nella finestra di un plug-in su una traccia c'è in alto la riga **Sidechain**. Lì scegli **Nessun sidechain** o un bus. Se il plug-in non ha un ingresso sidechain, la selezione è bloccata. I bus che creerebbero un anello di feedback sono bloccati e riportano l'indicazione “(creerebbe un anello di feedback)”. La scelta si può annullare.

}{}}**Bande EQ:** le campane e gli shelf nel modulo EQ di una traccia hanno il tasto **SC**. Il tasto sceglie che cosa ascolta il rilevatore della banda: **Segnale proprio della banda** o un bus. Il sidechain agisce insieme a **DYN** ([sezione 9.3](#k9-3)). Nel menu **ANALYZER** la voce **SC** mostra lo spettro del sidechain come linea tratteggiata nel colore della banda, sulla stessa scala del threshold. **SC** si imposta solo in modalità Manual. Su gruppi, bus AUX e master il tasto non c'è.

Se un bus viene eliminato, {{tutti i plug-in e le bande EQ che lo ascoltano perdono il loro sidechain. Nelle bande EQ si disattiva anche **DYN**.}{tutte le bande EQ che lo ascoltano perdono il loro sidechain. Si disattiva anche **DYN**.}}

**Key voce di AUTO MIX:** con gli stili di mix **Servizio / magazine**, **Podcast / talk** e **Trailer / promo** AUTO MIX crea il bus AUX “Key voce” senza uscita se il progetto contiene musica o ambiente. Tutte le tracce voce e di presa diretta lo alimentano con un send pre-fader a 0 dB. Sulle tracce di musica e ambiente AUTO MIX imposta nel modulo EQ quattro campane dinamiche a 500 Hz, 1 kHz, 2 kHz e 4 kHz, che ascoltano questo bus. Le bande completano il ducking nell'automazione del volume ([sezione 7.1](#k7-1)). Non ricevono queste bande le tracce di effetti né le tracce di cui conservi l'automazione con **Mantieni i miei**. In modalità Assist vedi le bande con clic destro su **EQ** \> **Visualizza...**, in modalità Manual puoi modificarle. Con un altro stile di mix il successivo AUTO MIX rimuove le bande. Il bus AUX resta finché non lo elimini.

### 8.7 VCA e Link

**VCA:** un fader VCA cambia insieme il volume di più channel strip, ma non porta audio proprio. Il suo livello e la sua automazione si aggiungono al fader di ogni membro. I membri possono essere tracce, gruppi e bus AUX.

- **Assegnare:** nel channel strip fai clic sul campo **VCA** e scegli **Nessun VCA**, un VCA esistente o **Nuovo VCA**. Un nuovo VCA si chiama “VCA 1”, “VCA 2” ecc. Un progetto ha fino a otto VCA.
- **Channel strip VCA:** si trova dopo i bus AUX e ha fader, **S**, **M** e modalità di automazione. Sopra il fader c'è il numero di membri. **S** e **M** agiscono su tutti i membri. Con un clic destro scegli **Rinomina VCA...** o **Elimina VCA**. Dopo l'eliminazione i membri suonano senza la quota del VCA.
- **I membri del VCA seguono il VCA:** questa voce si trova nel menu contestuale del mixer. Nell'impostazione predefinita è attiva. Il fader di un membro mostra allora la somma del proprio valore e del VCA, e trascinandolo cambi il proprio valore. Se la voce è disattivata, il fader resta sul proprio valore e un segno indica la somma. Alla fine della corsa del fader e con un VCA su -inf questo vale anche con la voce attiva.
- **Timeline:** nella vista Volume di un membro una linea blu con la scritta VCA mostra che cosa agisce alla fine: curva propria, valore del VCA e curva del VCA. Serve solo come indicazione. Si modifica la curva propria.
- Se il gruppo VOICE è membro di un VCA, il fader di questo VCA è fisso in modalità Assist, come il fader di VOICE.

**Link:** un Link collega tracce in modo che volume, mute, solo e armamento per la registrazione reagiscano insieme. Nel channel strip di una traccia fai clic sul campo **LINK** e scegli **Nessun Link**, un Link esistente o **Nuovo Link**. Un nuovo Link si chiama “Link 1”, “Link 2” ecc. Un progetto ha fino a 16 Link. Nel sottomenu **Impostazioni di ...** trovi **Link attivo**, **Collega volume**, **Collega mute**, **Collega solo**, **Collega registrazione**, **Rinomina Link...** ed **Elimina Link**.

- I fader si muovono in modo relativo: ogni membro cambia dello stesso valore in dB.
- {{Tieni premuto Control per sospendere il Link per un singolo comando. }{}}**Sospendi tutti i Link (frizione)** disattiva temporaneamente tutti i Link. La frizione non viene salvata.
- I Link agiscono {{nel mixer, nell'intestazione della traccia e sulla superficie MCU.}{nel mixer e nell'intestazione della traccia.}} Una traccia con protezione registrazione non viene armata nemmeno tramite un Link.

### 8.8 Master

Il master è la somma che viene esportata.

- Fader del master con automazione.
- **PRE-GAIN** (fino a 24 dB in su o in giù) prima del fader. Qui AUTO MIX deposita la sua compensazione di livello, così dopo il passaggio alla modalità Manual il fader si trova a 0 dB. Trascinando cambi il valore, Shift consente passi fini, il doppio clic lo riporta a 0.
- **EQ** e **CMP** (compressore bus), solo in modalità Manual.
- **Misuratori di livello:** livello di picco sinistro e destro e loudness in LUFS come valore momentaneo, a breve termine e integrato. Il valore grande LUFS I è verde se si scosta al massimo di 1 LU dall'obiettivo, arancione fino a 3 LU e rosso oltre.
- **LRA**: la gamma di loudness, cioè quanto varia la loudness nel corso del programma.
- Indicatore **CLIP**: si accende dopo un clipping. Un clic sul channel strip lo azzera.
- **MONO** e **DIM** in basso nel channel strip master: **MONO** riproduce il mix in mono sugli altoparlanti (L+R), **DIM** abbassa gli altoparlanti di 20 dB. Entrambi agiscono solo sugli altoparlanti, non sull'esportazione e sui misuratori di livello, e non vengono salvati.

{{Il channel strip dedicato **CUE** alimenta il percorso delle cuffie (**CUFFIE**) e ha uno slot insert.

}{}}## 9 I moduli audio

Ognuno dei nove moduli audio ha una propria finestra. Tutte le finestre hanno la stessa struttura, così ti orienti subito in ogni modulo. La visualizzazione si basa sugli stessi valori con cui calcolano anche l'ascolto e l'esportazione.

**Struttura delle finestre**

- **Riga di intestazione:** a sinistra il pulsante on/off, accanto il nome del modulo e il nome della traccia. Segue lo stato con un punto colorato. A destra, a seconda del modulo, ci sono il menu dei preset, altri menu e **Reimposta ad AUTO MIX**.
- **Grafico:** mostra che cosa fa il modulo. La curva efficace è chiara, ciò che viene misurato (spettro, andamento del livello) appare come superficie blu-viola, la riduzione di livello in ciano. Bande e sezioni hanno colori propri. A destra del grafico molti moduli hanno misuratori di livello, per esempio IN, OUT e GR.
- **Barra dei chip** sotto il grafico: modalità di funzionamento, tasti di ascolto e in alcuni moduli un tasto con un valore in dB che imposta l'intervallo di visualizzazione del grafico. Una riga informativa indica la latenza e le proprietà fisse del modulo.
- **Barra dei controlli:** i controlli in gruppi con un titolo, per esempio LEVEL, TIME e OUTPUT.

Le scritte di controlli, interruttori, schede e gruppi sono in inglese in ogni lingua. Stato, legende, avvisi e menu compaiono nella lingua dell'app.

**Stato nella riga di intestazione**

- “Valori da AUTO MIX” (punto blu)
- “Modificato (diverso da AUTO MIX)” (punto arancione)
- “Nessun AUTO MIX ancora - mostra la riproduzione”
- “Non ancora analizzato - registra un take o esegui AUTO MIX”
- “Assist: solo lettura - modifica in Manual”

**Reimposta ad AUTO MIX** ripristina i valori dell'automatismo. Questo pulsante c'è in EQ, COMP, DE-ESS, TAME e SATURATE.

**Uso**

- I controlli si regolano trascinando in verticale. In EQ, COMP, DE-ESS, TAME e SATURATE un clic senza trascinare apre un campo in cui digiti il valore.
- Le finestre restano davanti alla finestra principale, anche durante la riproduzione. Le loro dimensioni si possono cambiare, solo la finestra del riverbero ha dimensioni fisse.
{{- Cmd+Z, Cmd+Shift+Z}{- Con una tastiera collegata: Cmd+Z, Cmd+Shift+Z}}, Cmd+S e la barra spaziatrice funzionano anche quando una finestra di modulo è in primo piano.

**In modalità Assist** clic destro sul tasto nel channel strip \> **Visualizza...** apre il modulo bloccato. I controlli sono scuriti e mostrano i valori con cui calcola l'ascolto. Sotto il modulo compaiono “Impostato da **AUTO MIX**” e “Assist: solo visualizzazione”. Il pulsante **Modifica in Manual** passa alla modalità Manual e sblocca il modulo. Per EQ e COMP su gruppi e master l'avviso dice “Gruppi e master: funziona solo in modalità Manual”.

**Preset** (EQ, DE-ESS, TAME, SATURATE, REPAIR e REVERB): il pulsante mostra il nome del preset a cui corrisponde l'impostazione. Dopo una modifica compare un asterisco. Il menu contiene i preset di fabbrica per categorie, inoltre {{“Utente”, “Salva preset...” e “Mostra cartella preset”. I preset propri si trovano in `~/Library/Application Support/voyzSESSION/Presets/`.}{“Utente” e “Salva preset...”. Lì rimuovi un preset tuo con **Elimina preset**.}} In modalità Assist i preset non si possono caricare. Il compressore ha un proprio menu dei preset (vedi [9.6](#k9-6)), NR e DE-BREATH non hanno preset.

### 9.1 REPR: Restauro (De-Click e De-Plosive)

De-Click rimuove clic e schiocchi della bocca, De-Plosive abbassa le esplosive di P e B sotto i 240 Hz. La finestra si chiama REPAIR.

[[IMG:repr.png|Il modulo REPAIR con De-Click e De-Plosive]]

Il grafico mostra in alto l'intera traccia e sotto una lente attorno alla testina. I clic trovati compaiono come punti sopra la forma d'onda. La legenda distingue “Registrazione” e “Rimosso dal de-click” (ciano). La riga informativa indica la latenza (0 ms) e il numero di clic riparati, anche al minuto.

La barra dei controlli ha due gruppi, ciascuno con un proprio pulsante on/off nel titolo: **DE-CLICK** e **DE-PLOSIVE**.

| Controllo      | Intervallo   | Impostazione predefinita | Funzione                                                                     |
|----------------|--------------|--------------------------|------------------------------------------------------------------------------|
| SENSITIVITY    | da 0 a 10    | 4                        | Quanti clic vengono rilevati, un valore più alto include anche clic più deboli |
| FREQUENCY SKEW | da -10 a +10 | 0                        | Sposta rilevamento e riparazione verso frequenze più basse o più alte        |
| CLICK WIDENING | da 0 a 10 ms | 4 ms                     | Prolunga la riparazione attorno a ogni clic, per clic con una coda           |

Un doppio clic riporta un controllo all'impostazione predefinita{{, con il tasto Shift premuto regoli in modo fine.}{.}} **CLICKS ONLY** riproduce solo ciò che De-Click rimuove. Agisce solo in riproduzione e mai nell'esportazione. De-Plosive lavora dal vivo e senza latenza con impostazioni fisse. Agisce solo sulle tracce voce.

REPAIR non ha preset di fabbrica, i preset propri si possono salvare. In modalità Assist De-Click non lavora sulle tracce voce. Lo stato dice “Assist: impostazioni fisse, attiva con REPR”. In modalità Manual attivi De-Click e De-Plosive nel modulo.

### 9.2 NR: Riduzione del rumore

NR rimuove rumori di fondo costanti come ventole, ronzio o rumore ambientale. Una rete neurale separa la voce dal rumore.

[[IMG:nr-2.png|Il modulo NR con il controllo AMOUNT]]

Il pulsante on/off si trova, come in tutti i moduli, a sinistra nella riga di intestazione. Lo stato dice “Attivo dal vivo in ascolto ed esportazione”, “NR disattivato - attivalo in alto a sinistra”, “Nessun NR durante l'ascolto dell'ingresso (traccia armata)” o “Parte con la riproduzione”.

Durante la riproduzione il grafico mostra lo spettro: l'ingresso come linea, l'uscita come superficie e ciò che viene rimosso in ciano. Senza riproduzione compare “Avvia la riproduzione per vedere i livelli”.

Il gruppo **REDUCTION** ha un solo controllo, **AMOUNT** (da 0 a 100, impostazione predefinita 100). Un doppio clic lo porta a 100{{, con il tasto Shift premuto regoli in modo fine.}{.}} La modifica agisce subito sull'ascolto.

NR è disponibile su tutte le tracce, sulle tracce voce e su tutte le tracce contributi. È disattivato nell'impostazione predefinita e nemmeno AUTO MIX lo attiva. In modalità Assist il tasto NR si limita ad attivare e disattivare NR, in modalità Manual apre il modulo.

### 9.3 EQ: Equalizzatore

L'EQ modifica il suono di una traccia, per esempio per rendere una voce più brillante o più calda o per abbassare frequenze rimbombanti.

[[IMG:eq.png|Il modulo EQ con analizzatore, bande e controlli della dinamica]]

Nella riga di intestazione, oltre agli elementi consueti, ci sono il menu dei preset e il pulsante **ANALYZER**. Sotto il grafico ci sono nove pulsanti delle bande con frequenza e guadagno: Low cut (passa-alto, da 20 Hz a 1 kHz, 12 dB/oct), da Bell 1 a Bell 5, High shelf, High cut (passa-basso, da 1 a 20 kHz, 12 dB/oct, disattivato nell'impostazione predefinita) e Air (shelf, 8 kHz, disattivato nell'impostazione predefinita). Una “D” sul pulsante della banda indica una banda dinamica, una “S” una banda ascoltata in solo. I punti delle bande si possono trascinare nel grafico.{{ La rotella del mouse sopra un punto cambia il Q.}{}} Il grafico disegna ogni curva di banda con una linea sottile e la curva complessiva in chiaro. A destra IN e OUT mostrano il livello prima e dopo l'EQ.

La barra dei controlli vale per la banda scelta. Gruppo **BAND**:

| Controllo | Intervallo                                                |
|-----------|-----------------------------------------------------------|
| FREQ (Hz) | Frequenza in Hz                                           |
| GAIN (dB) | da -18 a +18 dB                                           |
| Q         | Campane da 0,15 a 14, shelf da 0,1 a 10, tagli da 0,3 a 4 |

Si aggiungono il pulsante on/off della banda e **SOLO**. {{SOLO (oppure Alt+clic su un punto della banda, finché lo tieni premuto) riproduce}{SOLO riproduce}} solo la gamma di frequenze di questa banda. Funziona anche in modalità Assist e non influisce mai sull'esportazione.

Gruppo **DYNAMICS**: con **DYN** campane e shelf diventano dinamici. La banda reagisce allora al livello e abbassa una frequenza, per esempio, solo quando diventa troppo forte. Controlli: **RANGE** (da -24 a +24 dB), **THRESHOLD** (da -80 a 0 dB), **ATTACK** (da 0,1 a 500 ms), **RELEASE** (da 5 ms a 5 s). Con **AUTO** il tempo di rilascio si adatta al materiale e il controllo RELEASE resta inattivo.

**Sidechain:** con **SC** la banda dinamica ascolta un bus AUX invece del proprio segnale. Il menu offre “Segnale proprio della banda” e i bus AUX esistenti. Un bus che creerebbe un anello di feedback è bloccato e riporta l'indicazione “(creerebbe un anello di feedback)”. Senza bus AUX compare “Nessun bus AUX”. SC agisce insieme a DYN. La riga accanto ai controlli dice allora per esempio “Il rilevatore ascolta ... (sidechain)”. Nell'analizzatore il livello del sidechain compare come linea tratteggiata nel colore della banda, con la scritta SC. Il sidechain esiste sulle tracce, non su gruppi e master. Come si crea un bus AUX è spiegato {{nel capitolo 8.}{nella [sezione 8.5](#k8-5).}}

**Analizzatore:** mostra livelli di banda a 1/6 di ottava. Il menu **ANALYZER** offre:

- Visualizzazione: **POST** (dopo l'EQ), **PRE+POST** (prima dell'EQ come linea, dopo l'EQ come superficie, enfasi in chiaro, attenuazione in ciano), **OFF** e **SC** (linea del sidechain).
- Risoluzione: da Bassa (1024) a Massima (8192).
- Velocità: da Molto lento a Molto veloce.
- Intervallo: 60, 90 o 120 dB.
- Tilt: OFF, 3.0 o 4.5 dB/oct.
- Freeze (mantiene i picchi). Un trattino blu sul pulsante indica che Freeze è attivo.

La legenda in basso a sinistra nel grafico indica che cosa viene mostrato.

### 9.4 TAME: Risonanza

TAME riconosce singoli toni fastidiosi, taglienti o rimbombanti e li abbassa solo nel momento in cui compaiono.

[[IMG:tame.png|Il modulo TAME (risonanza)]]

Il grafico mostra lo spettro di ingresso come superficie (asse delle frequenze in alto). L'attenuazione taglia la superficie dall'alto sotto forma di valli sotto la linea dello zero. **MAX CUT** è lì una linea tratteggiata che si può trascinare con la maniglia a sinistra. “MAX” indica l'attenuazione massima. Nella riga di intestazione due pulsanti a freccia a sinistra nel campo dei preset scorrono i preset.

**Bande di sensibilità:** con fino a otto bande stabilisci in quali gamme di frequenza TAME lavora in modo più o meno marcato. Forme: Low cut, Low shelf, Bell, Band pass, Band reject, Tilt, High shelf, High cut.

- Un doppio clic su un punto libero crea una banda (al bordo sinistro Low cut, al bordo destro High cut, altrimenti Bell). Un doppio clic sul punto di una banda la attiva o la disattiva.
- Clic destro su un punto libero: “Aggiungi ...” con la forma. Clic destro sul punto di una banda: scelta della forma, “Bypass banda” o “Attiva banda”, “Elimina banda”.
- Per la banda scelta compare nel grafico un riquadro della banda: on/off, le otto forme, **FREQ**, **DEPTH** e, a seconda della forma, **Q** o **SLOPE**, più un cestino.{{ La rotella del mouse sopra un punto cambia Q o SLOPE.}{}}

| Controllo        | Intervallo         | Funzione                                                        |
|------------------|--------------------|-----------------------------------------------------------------|
| DEPTH            | da 0 a 10          | Entità dell'abbassamento                                        |
| DETAIL           | da 0 a 10          | Quanto finemente vengono separati i singoli toni                |
| ATTACK, RELEASE  | da 0 a 10          | Tempo di attacco e di rilascio                                  |
| TILT, LO e HI    | da 0,1 a 10        | DETAIL, ATTACK e RELEASE separati per frequenze basse e alte    |
| MAX CUT          | da OFF a 24 dB     | Abbassamento massimo                                            |
| WET TRIM         | da -18 a +18 dB    | Livello del segnale elaborato                                   |
| MIX              | da 0 a 100         | Quota del segnale elaborato                                     |
| OUT              | da -18 a +18 dB    | Livello di uscita                                               |

I gruppi si chiamano AMOUNT (DEPTH, DETAIL), TIME (ATTACK, RELEASE), TILT, SCALE (MAX CUT, WET TRIM) e OUTPUT (MIX, OUT).

Barra dei chip: **SOFT** / **HARD** (funzionamento morbido o deciso), **BYPASS** (come il pulsante on/off), **DELTA** (riproduce solo ciò che è stato rimosso), **LOW LATENCY** e l'intervallo di visualizzazione. La riga informativa indica la latenza. Senza LOW LATENCY può comparire l'aggiunta “bassa latenza mentre la traccia è in ascolto”.

Ci sono 15 preset di fabbrica nelle categorie Generale, Parlato, Mix e Musica, per esempio “Voce - punto di partenza”.

### 9.5 DES: De-esser

Il de-esser ammorbidisce i suoni taglienti di S, SC e Z senza rendere la voce opaca. La finestra si chiama DE-ESS.

[[IMG:deesser.png|Il modulo DE-ESS]]

Nella barra dei chip sotto il grafico ci sono i commutatori **SINGLE VOCAL** / **ALLROUND** (voce singola o materiale misto) e **WIDE** / **SPLIT** (abbassa l'intero segnale o solo la gamma di frequenze tagliente).

Il grafico ha due parti. A sinistra **DETECTOR BAND** mostra la gamma di frequenze a cui reagisce il de-esser (con SPLIT: DETECTOR BAND - SPLIT REDUCTION). Lì si possono trascinare i limiti. A destra c'è l'andamento del livello: livello del rilevatore come superficie, ingresso come linea, abbassamento in ciano. Il threshold è una linea che si può trascinare. Accanto, a destra, DET e GR mostrano il livello del rilevatore e l'abbassamento.

| Controllo | Intervallo                | Funzione                                     |
|-----------|---------------------------|----------------------------------------------|
| THRESHOLD | da -INF a 0 dB            | Soglia di intervento                         |
| RANGE     | da 0 a 24 dB              | Abbassamento massimo                         |
| HIGH-PASS | da 2 a 20 kHz             | Limite inferiore della banda del rilevatore  |
| LOW-PASS  | da 2 a 20 kHz             | Limite superiore della banda del rilevatore  |
| LOOKAHEAD | da 0 a 15 ms, ON o OFF    | Interviene già poco prima della S            |

I gruppi si chiamano LEVEL, DETECTOR e TIME. **TRIGGER** e **REMOVED** in alto nel grafico di sinistra riproducono il segnale a cui reagisce il de-esser o ciò che è stato rimosso. Durante l'ascolto il relativo avviso compare nel grafico. La riga informativa indica la latenza attuale. In modalità Assist RANGE si regola in base alla voce misurata sulle tracce voce e presa diretta; su tutte le altre tracce RANGE è fisso a 2 dB. Nell'impostazione predefinita in questa modalità il de-esser è attivo solo sulle tracce voce e presa diretta. Ci sono otto preset di fabbrica nelle categorie Voce e Mix, per esempio “Voce maschile - banda larga”.

### 9.6 CMP: Compressore

Il compressore bilancia i passaggi forti e quelli deboli, così la voce suona uniforme e presente. La finestra si chiama COMP.

[[IMG:comp.png|Il modulo compressore con curva caratteristica e andamento del livello]]

Nella barra dei chip sotto il grafico scegli il modo di funzionamento: **SMOOTH** (morbido, orientato al valore medio), **CLEAN** (orientato ai picchi, per il parlato) o **BUS** (orientato ai picchi, stereo collegato, per gruppi e master). La riga informativa accanto descrive che cosa è impostato in modo fisso nel modo di funzionamento scelto.

Il grafico mostra a sinistra la curva caratteristica (TRANSFER CURVE). A destra scorre l'andamento del livello: ingresso come superficie, uscita come linea, riduzione di livello in ciano. Il threshold è una linea con il suo valore e si può trascinare nel grafico. A destra IN, OUT e GR mostrano i livelli.

| Controllo | Intervallo                 | Funzione                                   |
|-----------|----------------------------|--------------------------------------------|
| THRESHOLD | da -60 a 0 dB              | Livello a partire dal quale si comprime    |
| RATIO     | da 1:1 a 100:1             | Entità della compressione                  |
| KNEE      | da 0 a 24 dB               | Intervento morbido o netto                 |
| RANGE     | da 0 a 60 dB (60 = OFF)    | Riduzione di livello massima               |
| ATTACK    | da 0,1 a 250 ms            | Tempo di attacco                           |
| RELEASE   | da 5 ms a 2,5 s, AUTO      | Tempo di rilascio                          |
| HOLD      | da 0 a 500 ms              | Tempo di mantenimento prima del rilascio   |
| MAKEUP    | da -12 a +24 dB, AUTO      | Compensa la riduzione di livello           |
| MIX       | da 0 a 100 %               | Quota del segnale compresso                |

I gruppi si chiamano LEVEL, TIME e OUTPUT. HOLD e RANGE agiscono solo con CLEAN e BUS. Con SMOOTH non mostrano alcun valore. **AUTO** sotto RELEASE adatta il tempo di rilascio al materiale. Con SMOOTH varia tra 0,75 e 1,5 volte il valore impostato, le estremità della scala del controllo mostrano questo intervallo. **AUTO** sotto MAKEUP esiste con CLEAN e BUS. Il pulsante mostra la compensazione in dB.

Il pulsante dei preset nella riga di intestazione indica il preset a cui corrisponde l'impostazione. Se dopo c'è un asterisco, ratio e threshold sono misurati dalla voce. Un preset imposta modo di funzionamento, ratio, knee, tempi e mix, ma non threshold e makeup. Preset di fabbrica per le tracce: Parlato - broadcast, Parlato - delicato, Musica - bus glue, Musica - tappeto denso, Ambiente - pad, Effetti - contieni i picchi. Per gruppi e master: Master - glue, Master - densità, Master - controllo picchi, Gruppo - dialoghi, Gruppo - musica. “Valori AUTO MIX” ripristina l'impostazione dell'automatismo.

### 9.7 BRTH: De-Breath

De-Breath abbassa i rumori del respiro tra le frasi senza alterare il parlato. I respiri vengono riconosciuti dal suono, non solo dal volume. La finestra si chiama DE-BREATH.

[[IMG:debreath-2.png|Il modulo DE-BREATH con panoramica e lente]]

Il grafico mostra in alto l'intera traccia e sotto una lente attorno alla testina con la forma d'onda prima e dopo l'elaborazione. La legenda distingue “Registrazione”, “Attenuato” e “Incerto”.

- Un clic su un respiro rilevato lo esclude dall'elaborazione, un altro clic lo include di nuovo.
- Un clic su un respiro incerto lo abbassa.
{{- Tenendo premuto il tasto Alt trascini su un respiro e lo segni a mano.

Quando il mouse passa sopra un respiro, un avviso ne indica lo stato e che cosa fa un clic.}{- Con una tastiera collegata: tieni premuto Alt e trascina su un respiro per segnarlo a mano.}}

Barra dei chip: la sensibilità cambia a ogni clic: **NORMAL**, **THOROUGH** (prende anche respiri brevi e deboli), **CAREFUL** (abbassa solo i respiri evidenti). In modalità Assist è fissa su NORMAL. **BREATHS ONLY** riproduce solo i respiri, solo nell'ascolto e mai nell'esportazione. La riga informativa indica la latenza (0 ms) e per esempio “Respiri trovati: 12, 2 a mano, 1 incerti”.

Nel gruppo **REDUCTION** il controllo **RANGE** imposta di quanto viene abbassato ogni respiro rilevato (da 0 a 24 dB, impostazione predefinita 12 dB). Un doppio clic sul controllo apre un campo di inserimento. Il gruppo **HELP** riassume l'uso.

De-Breath agisce nel punto della catena in cui si trova BRTH (standard: dopo il compressore). Agisce in riproduzione ed esportazione, ma non durante la registrazione. Il tasto BRTH esiste su ogni traccia. In modalità Assist attiva e disattiva De-Breath; nell'impostazione predefinita è attivo sulle tracce voce e disattivato sulle tracce contributi.

### 9.8 SAT: Saturate

Saturate aggiunge una saturazione come quella prodotta da una valvola o da un nastro. Il modulo agisce solo in modalità Manual ed è disattivato nell'impostazione predefinita. La finestra si chiama SATURATE.

[[IMG:sat-2.png|Il modulo SATURATE con curva caratteristica e spettro]]

Nella barra dei chip sotto il grafico scegli **TUBE** o **TAPE**, ciascuno combinabile con **WARM**. Il grafico mostra a sinistra la curva caratteristica (TRANSFER CURVE) e a destra lo spettro, con l'ingresso (IN) come linea e l'uscita (OUT) come superficie. A destra IN e OUT mostrano il livello di picco. Sopra 0 dBFS l'indicazione diventa rossa.

| Controllo | Intervallo        | Funzione                        |
|-----------|-------------------|---------------------------------|
| DRIVE     | da 0 a 100        | Intensità della saturazione     |
| MIX       | da 0 a 100        | Quota del segnale saturato      |
| OUTPUT    | da -24 a +24 dB   | Livello di uscita               |

I gruppi si chiamano AMOUNT (DRIVE, MIX) e OUTPUT. Sotto DRIVE è indicato quanto cambia il livello con un segnale debole, per esempio “Livello +1.5 dB”. La riga informativa indica la latenza. Ci sono nove preset di fabbrica nelle categorie Generale, Valvola, Nastro e Warm, per esempio “Pulito” o “Valvola - colore delicato”.

### 9.9 REV: Riverbero

Il riverbero colloca una voce in un ambiente, dalla piccola cabina dello speaker alla grande sala. Agisce solo in modalità Manual ed è l'ultimo anello della catena. Una traccia voce diventa stereo a partire dal riverbero e la coda di riverbero è inclusa nell'esportazione. La finestra si chiama REVERB.

[[IMG:rev-2.png|Il modulo riverbero (REVERB)]]

Nella riga di intestazione ci sono il pulsante on/off (come il tasto REV nel channel strip), il menu dei preset e **Salva**. Salva memorizza l'impostazione attuale come preset proprio.

Il grafico mostra lo spettro dell'uscita e le curve delle bande. Con le schede **DECAY TIME** e **POST EQ** scegli quali bande modificare. Un clic nel grafico crea una banda. Ogni scheda ha fino a sei bande. Una banda ha on/off, forma, **FREQ**, **Q** e

- con DECAY TIME **RATE**: cambia il tempo di riverbero in questa gamma di frequenze (forme Bell, Low Shelf, High Shelf, Notch);
- con POST EQ **GAIN** e la pendenza: cambia il suono del riverbero (forme Bell, Low Shelf, Low Cut, High Shelf, High Cut).

| Controllo     | Intervallo      | Impostazione predefinita | Funzione                               |
|---------------|-----------------|--------------------------|----------------------------------------|
| DISTANCE      | da 0 a 100 %    | 50 %                     | Distanza percepita della voce          |
| BRIGHTNESS    | da 0 a 100 %    | 50 %                     | Brillante o scuro                      |
| CHARACTER     | da 0 a 100 %    | 30 %                     | Colore timbrico dell'ambiente          |
| SPACE         | da 0,2 a 10 s   | 2,5 s                    | Tempo di riverbero, dimensione dell'ambiente |
| DECAY RATE    | da 50 a 200 %   | 100 %                    | Velocità di decadimento                |
| STEREO WIDTH  | da 0 a 120 %    | 70 %                     | Ampiezza stereo                        |
| MIX           | da 0 a 100 %    | 30 %                     | Quota del riverbero                    |
| PREDELAY      | da 0 a 500 ms   | 0 ms                     | Distanza tra voce e riverbero          |

I gruppi si chiamano ROOM (DISTANCE, BRIGHTNESS, CHARACTER), DECAY (SPACE, DECAY RATE) e OUTPUT (STEREO WIDTH, MIX). In basso ci sono INPUT e OUTPUT (da -60 a +12 dB), ciascuno con un PAN. Ci sono 29 preset di fabbrica nei gruppi Ambience, Small, Medium, Large, Very Large e Voice, per esempio Vocal Booth, Narrator Polish e Radio Studio.

{{## 10 Plug-in e slot insert

Negli slot insert carichi plug-in di altri produttori nei formati Audio Unit (AU, anche AUv3) e VST3. Gli strumenti virtuali non vengono proposti. I plug-in sono attivi solo in modalità Manual. In modalità Assist gli slot sono visibili, ma senza effetto.

Ogni traccia, ogni gruppo, ogni bus AUX e il master hanno cinque slot ciascuno, il channel strip CUE ne ha uno. I plug-in lavorano nell'ordine dall'alto in basso e seguono i moduli integrati.

### 10.1 Inserire un plug-in

1.  Fai clic su uno slot vuoto. Si apre la selezione, ordinata per produttore.
2.  Scegli il plug-in. La finestra del plug-in si apre subito.

### 10.2 Comandi sullo slot

| Comando                           | Funzione                                                                       |
|-----------------------------------|--------------------------------------------------------------------------------|
| Clic sul nome                     | Apre la finestra del plug-in                                                   |
| Simbolo on/off o Cmd+clic         | Bypass (esclude il plug-in)                                                    |
| x al passaggio del mouse          | Rimuove il plug-in (Cmd+Z lo ripristina)                                       |
| Clic destro                       | Menu con Apri editor, Bypass, Rimuovi e Rianalizza plug-in...                  |

Il tasto **BYP** a destra nel titolo **INSERTS** di un channel strip di traccia esclude tutti i plug-in in una volta ([sezione 8.2](#k8-2)). I plug-in sulle tracce possono ascoltare un sidechain ([sezione 8.6](#k8-6)).

Se una finestra di plug-in è in primo piano, l'app continua a passare al trasporto la barra spaziatrice (Play/Stop), il tasto R (registrazione) e Home.

### 10.3 Elenco dei plug-in e nuova scansione

All'avvio l'app controlla i plug-in installati. Ogni plug-in viene testato in un proprio processo ausiliario. Se un plug-in va in crash, finisce in una lista di blocco e non mette a rischio l'app. Dopo l'installazione di nuovi plug-in o l'aggiornamento di un plug-in, scegli nel menu dello slot **Rianalizza plug-in...**. In questo modo si svuota anche la lista di blocco e i plug-in non più presenti scompaiono dall'elenco.

Il ritardo (latenza) dei plug-in viene compensato automaticamente, anche su gruppi, bus AUX e master e su tutti i percorsi formati da uscite e send.

}{}}## 11 Automazione

L'automazione registra i movimenti dei controlli e li ripete a ogni riproduzione. Così, per esempio, un punto diventa automaticamente più basso e un altro più alto. L'automazione è disponibile in modalità Manual. In modalità Assist il tasto AUTO appare in grigio.

### 11.1 Parametri automatizzabili

- Volume (fader) su tracce, gruppi, bus AUX, VCA e master
- Pan
- Mute
{{- **Parametri dei plug-in:** ogni controllo di un plug-in che muovi durante la registrazione dell'automazione, sulle tracce come su gruppi, bus AUX e master

Il channel strip CUE non ha automazione.
}{}}
### 11.2 Modalità di automazione

Scegli la modalità con il tasto di automazione nel channel strip. Nomi e comportamento corrispondono a quelli delle DAW più diffuse:

| Modalità            | Colore       | Comportamento                                                                                                                            |
|---------------------|--------------|------------------------------------------------------------------------------------------------------------------------------------------|
| READ                | grigio       | Riproduce la curva. Il fader si può comunque muovere, un indicatore mostra il valore dell'automazione.                                   |
| TOUCH               | azzurro      | Scrive solo finché il controllo viene toccato. Dopo il rilascio torna entro 0,25 secondi alla curva esistente.                           |
| LATCH               | blu scuro    | Scrive dal primo tocco e mantiene l'ultimo valore fino a STOP.                                                                           |
| WRITE               | rosso        | Scrive ininterrottamente da PLAY, anche senza tocco. Dopo un passaggio la traccia passa automaticamente a TOUCH.                         |
| TRIM (aggiuntiva)   | giallo       | Non scrive valori assoluti, ma una correzione della curva esistente, per esempio un intero ducking 2 dB più in basso.                    |

Automazione del mute: in **TOUCH** il tasto Mute funziona come un pulsante momentaneo e silenzia finché resta premuto. In **WRITE** si scrive dall'avvio, in **LATCH** fino a STOP.

### 11.3 Automazione nella timeline

Nell'intestazione della traccia commuti la vista tra forma d'onda e Volume.{{ Alt+clic commuta tutte le tracce.}{}} Nella vista Volume vedi la curva e puoi {{impostare, spostare ed eliminare punti (selezionali e premi Canc).}{impostare e spostare punti ed eliminarli con un doppio tocco.}} Anche il ducking di AUTO MIX è visibile qui come curva.

I gruppi, i bus AUX e il master possono mostrare ciascuno una propria corsia sotto le tracce. Per impostazione predefinita queste corsie sono nascoste. Il pulsante **BUS** sopra le intestazioni delle tracce apre un menu in cui mostri o nascondi ogni corsia singolarmente. La scelta viene salvata nel progetto. In modalità Manual nella corsia {{modifichi la curva del volume oppure, con **Scegli parametro ...**, un parametro di un plug-in sul bus.}{modifichi la curva del volume.}} In modalità Assist la corsia mostra soltanto la curva del volume. Un asterisco dopo il nome indica che il bus contiene automazione. Una corsia nascosta continua ad agire. **Mostra tutto** le mostra tutte.

Le modalità di automazione vengono salvate con il progetto.

## 12 Esportazione

Con **EXPORT** nella barra di trasporto crei i file di consegna: il mix finito, se vuoi {{la voce come file separato, il video con il nuovo audio o un MXF per la messa in onda.}{la voce come file separato o il video con il nuovo audio.}} Tutti i file finiscono in una cartella di consegna dedicata, i file esistenti non vengono sovrascritti.

### 12.1 Procedura

1.  In modalità Assist esegui **AUTO MIX** ([capitolo 7](#k7)), in modalità Manual completa il mix.
2.  {{Premi **EXPORT**. Si apre la finestra di esportazione.}{Tocca **EXPORT**. Si apre la finestra di esportazione. Senza abbonamento si apre la pagina **Abbonamento**; lì esporti le tracce montate senza elaborazione ([sezione 1.4](#k1-4)).}}
3.  Nel campo **Nome** inserisci un nome per la consegna. Se resta vuoto, viene usato il nome del progetto. Sotto, la riga “Cartella e file:” mostra come si chiameranno la cartella di consegna e i file.
4.  Scegli quali file devono essere creati ([sezioni 12.2](#k12-2), [12.4](#k12-4) e [12.8](#k12-8)). Se va consegnata solo una parte del progetto, metti la spunta nel gruppo **INTERVALLO** ([sezione 12.7](#k12-7)).
5.  {{Fai clic su **EXPORT** o premi Return.}{Tocca **EXPORT**.}} Se **Destinazione** è impostata su “Chiedi a ogni esportazione”, scegli ora la cartella di destinazione, altrimenti l'app scrive direttamente nella destinazione scelta.

Invece di esportare subito, con **Aggiungi alla coda** puoi raccogliere più esportazioni ed eseguirle una dopo l'altra ([sezione 12.9](#k12-9)).

La finestra di esportazione è suddivisa in gruppi: **NOME E DESTINAZIONE**, **INTERVALLO**, **VIDEO**, **AUDIO**, **PER ALTRI PROGRAMMI** e **LOUDNESS**. Se una casella è bloccata, accanto è indicato il motivo, per esempio {{“Nessun video nel progetto”, “Intervallo impostato - solo audio” o “Solo con una sorgente MXF”.}{“Nessun video nel progetto” o “Intervallo impostato - solo audio”.}}

{{**Destinazione:** nella riga **Destinazione** della finestra di esportazione scegli “Chiedi a ogni esportazione”, una delle ultime destinazioni usate oppure **Scegli cartella...**, per esempio una cartella su un server. La destinazione viene salvata nel progetto e quindi anche nei modelli. Se al momento dell'esportazione non è raggiungibile, per esempio perché l'unità del server non è connessa, o se mancano i permessi di scrittura, l'esportazione si interrompe con un messaggio invece di salvare i file in un altro posto. Nella finestra compare allora “Destinazione non raggiungibile - il server è connesso?”.}{**Destinazione:** nella riga **Destinazione** della finestra di esportazione scegli “Chiedi a ogni esportazione” oppure **Scegli cartella...**, per esempio una cartella in iCloud Drive, su una chiavetta USB o nella cartella dell'app. L'app ricorda la cartella anche dopo un riavvio. Se non è più raggiungibile, per esempio perché manca la chiavetta USB, la finestra lo indica; collegala o scegli di nuovo la cartella. La destinazione viene salvata nel progetto.}}

Nella cartella di destinazione viene creata una sottocartella con il nome della consegna. I file si chiamano per esempio `Beitrag_2026-11-19_v1_mix.wav` e `Beitrag_2026-11-19_v1_voice.wav`. A ogni esportazione successiva il numero di versione aumenta (v2, v3 ecc.).

### 12.2 Audio

| Riga                                            | Contenuto                                                                                               | Impostazione predefinita |
|-------------------------------------------------|---------------------------------------------------------------------------------------------------------|--------------------------|
| Mix audio                                       | Mix finito (stereo o mono)                                                                                     | on, WAV 24 bit           |
| Stem voce                                       | Solo la voce o le voci, per esempio per un nuovo mix in seguito                                         | off                      |
| Ogni traccia separatamente (un file per traccia, prima di gruppi e master) | Un file per traccia con fader, pan e automazione della traccia, ma senza gruppi, master e normalizzazione. Formato come per lo stem voce | off |

{{Formati disponibili: WAV, AIFF, AAC (.m4a), MP3, MP2 (.mp2), MP2 (.wav), FLAC e Opus.}{Formati disponibili: WAV, AIFF, AAC (.m4a) e FLAC. MP3, MP2 e Opus li scrive solo la versione per Mac; per questi passa il progetto al Mac ([sezione 15.9](#k15-9)).}}

| Impostazione                          | Scelta                                        | Limitazione                                          |
|---------------------------------------|-----------------------------------------------|------------------------------------------------------|
| Frequenza di campionamento            | Progetto, 44,1, 48, 88,2 o 96 kHz             | {{MP2 e MP3 al massimo 48 kHz, Opus sempre 48 kHz}{                                               }}      |
| Profondità di bit (WAV, AIFF, FLAC)   | 16 bit con dither, 24 bit, 32 bit float       | FLAC al massimo 24 bit                               |
{{| Bitrate (MP3, AAC, MP2, Opus)         | 128, 192, 256 o 320 kbit/s                    | 384 kbit/s solo con MP2                              |}{| Bitrate (AAC)                         | 128, 192, 256 o 320 kbit/s                    | In mono al massimo 256 kbit/s                        |}}

**Mono:** nella riga **Mix audio** scegli **Stereo** o **Mono** a destra del formato. Il file mono ha un solo canale e contiene la media dei canali sinistro e destro del mix finito. Ciò che sta al centro, come la voce, suona forte su due altoparlanti quanto nel mix stereo. Un misuratore che misura solo il file indica 3 LU in meno rispetto al target. Il messaggio dopo l'esportazione lo precisa. Le parti stereo ampie perdono livello in mono. Da una differenza di 1 LU, l'app indica di quanto il mix mono è più basso del mix stereo.{{ In mono i bitrate sono più bassi: MP2 al massimo 192 kbit/s, AAC e Opus al massimo 256 kbit/s. Secondo i propri requisiti, Apple Podcasts accetta file mono solo in MP3.}{}}

I file WAV ricevono un timestamp secondo lo standard BWF, a partire dal timecode iniziale del progetto.

**Ogni traccia separatamente:** i file si trovano nella stessa cartella di consegna e portano il numero e il nome della traccia, per esempio `Servizio_2026-12-04_v1_01_Voce.wav`. Tutti i file hanno la stessa lunghezza e iniziano all'inizio della timeline. Per questo in un altro programma si possono allineare direttamente uno sotto l'altro. I file delle tracce non vengono limitati. Se una traccia supera 0 dBFS, dopo l'esportazione l'app segnala che i file delle tracce vanno in clipping. In questo caso scegli per lo stem voce WAV a 32 bit float.

{{La lista di montaggio per altre DAW si trova nel gruppo **PER ALTRI PROGRAMMI** ([sezione 12.8](#k12-8)).}{L'elenco musiche si trova nel gruppo **PER ALTRI PROGRAMMI** ([sezione 12.8](#k12-8)).}}

### 12.3 Normalizzare

La spunta “Normalizza a -23 LUFS (...)” porta il file alla loudness obiettivo del profilo e limita i picchi con un limiter true peak. Il valore nell'etichetta dipende dal profilo. Con il profilo Studio 0 dB si normalizza invece a un livello di picco di 0 dBTP.

- In modalità Assist normalizza già AUTO MIX. L'esportazione restituisce il mix finito.
- In modalità Manual si normalizza solo se la spunta è attiva. Una riga nella finestra indica di quanto il file si scosterà allora dal tuo ascolto.
- La spunta vale ogni volta solo per l'esportazione corrente.
- Inoltre puoi scegliere “Limita la gamma di loudness (LRA a 6 LU, multibanda)”. Questa opzione riduce le grandi variazioni di volume.

{{### 12.4 Video e MXF

Nel gruppo **VIDEO** scegli **Video (MOV/MP4)** o **MXF (broadcast)**. È attiva l'opzione adatta al video caricato. L'immagine resta invariata e viene inserito il nuovo audio. Se è scelto un intervallo ([sezione 12.7](#k12-7)), entrambe le opzioni sono bloccate. L'inserimento del video si può interrompere con **Annulla** nella finestra di avanzamento: il file video iniziato viene eliminato, i file audio già scritti restano.

Per l'MXF ci sono impostazioni aggiuntive:

- **Profilo di delivery:** EBU R128, US ATSC - IT 8, Stereo, DE ARD/ZDF - HDF01a, JP ARIB - RDD9, FR CST - AS-10. Se la normalizzazione è attiva ([sezione 12.3](#k12-3)), nell'esportazione MXF il profilo di loudness segue il profilo di delivery. Nella finestra compare allora “Il profilo di loudness segue il profilo di delivery: ...” e la riga della normalizzazione indica già il nuovo obiettivo. Durante l'esportazione l'app cambia di conseguenza il profilo di loudness del progetto e indica il cambio nel messaggio dopo l'esportazione. Con Annulla revochi il cambio. Livelli dei take, linee di AUTO MIX e livelli delle regioni restano invariati.
- **Numero di tracce:** 8 o 16 tracce audio. I profili di delivery JP ARIB - RDD9 e FR CST - AS-10 consentono solo 8 tracce audio. Con questi profili l'app imposta 8 tracce e lo segnala.
- Preimpostazione per le tracce audio, per esempio “Mix 1+2, voce 7+8”. In “I miei preset” trovi le assegnazioni che hai salvato.
- **Assegnazione tracce:** per ogni traccia (da T1 a T8 o T16) stabilisci che cosa contiene (mix L o R, voce, muto o un canale della sorgente). Il nome di una traccia è solo un nome e non ne cambia il contenuto.

Con **Salva assegnazione come preset...** nell'elenco delle preimpostazioni salvi l'assegnazione corrente con un nome. Vengono salvati il numero di tracce e il contenuto e il nome di ogni traccia.

Accanto all'MXF viene creato automaticamente un foglio di assegnazione (`<Nome>_tracks.txt`) che descrive l'assegnazione effettiva delle tracce.

}{### 12.4 Video

Nel gruppo **VIDEO** scegli **Video (MOV/MP4)**. L'immagine viene ripresa invariata e il nuovo audio inserito. Se è scelto un intervallo ([sezione 12.7](#k12-7)), l'opzione è bloccata. Puoi fermare l'incorporazione del video con **Annulla** nella finestra di avanzamento: il file video iniziato viene rimosso, i file audio già scritti restano. Un MXF per la messa in onda lo scrive solo la versione per Mac.

}}### 12.5 Podcast: capitoli e dati dell'episodio

Per iniziare un nuovo podcast scegli **FILE** \> **Nuovo da modello** \> **Podcast (4 tracce, -16 LUFS)**. Il progetto contiene quindi quattro tracce, una per la voce, una per la presa diretta, una per l'ambiente e una per la musica, oltre al profilo di loudness Podcast e allo stile di mix Podcast / talk. L'editor dello script è visibile, video e prompter sono nascosti.

1.  Porta la testina all'inizio del capitolo e scegli **Imposta capitolo alla testina** nel menu **MARKER** sotto la timeline{{ (Cmd+Shift+Return)}{}}. Funziona anche durante la riproduzione.
2.  Inserisci il titolo: il capitolo appare come un segnalibro viola nel righello. Un clic sulla scritta apre il campo del titolo, trascinando il segnalibro sposti il capitolo, un doppio clic sul segnalibro elimina il capitolo. I capitoli senza titolo non vengono esportati. Immagine e link si inseriscono nella finestra Capitoli (**MARKER** \> **Modifica capitoli...**{{, Cmd+Shift+K)}{)}}.
3.  In **PROGETTO...** \> EPISODIO inserisci titolo, autore, programma, commento e immagine di copertina. L'immagine di copertina deve essere quadrata e misurare da 1400 a 3000 pixel, le immagini dei capitoli almeno 600 pixel.

Sotto EPISODIO la finestra di esportazione mostra il titolo e il numero dei capitoli e indica dove vengono scritti.{{ Solo il formato MP3 contiene titolo, copertina e capitoli.}{}} Finché il progetto non è stato salvato, la finestra propone il titolo dell'episodio come nome del file. {{All'esportazione il mix riceve i tag ID3 e i capitoli. Inoltre viene creato un file dei capitoli}{Nel file audio stesso titolo, copertina e capitoli ci sono solo con il formato MP3, che viene scritto dalla versione per Mac. All'esportazione viene però creato un file dei capitoli}} `<Nome>-chapters.json` secondo lo standard Podcasting 2.0, insieme alle immagini dei capitoli. Con almeno tre capitoli viene creato anche `<Nome>-youtube-chapters.txt` con indicazioni temporali e titoli da incollare nella descrizione del video su YouTube. Il primo capitolo vi compare a 00:00. YouTube richiede almeno tre capitoli di almeno 10 secondi ciascuno. Se un capitolo è più corto, il file non viene creato e il messaggio dopo l'esportazione ne indica il motivo. Capitoli, file dei capitoli e lista per YouTube vengono creati solo se esporti il **Mix audio**.

**Capitoli da un MP3:** se importi un MP3 con capitoli come primo materiale in un progetto vuoto, l'app importa i capitoli con titolo, immagine e link, oltre a titolo, autore e trasmissione. Così puoi continuare a lavorare su un episodio finito. Se il progetto contiene già materiale, i capitoli diventano marker.

### 12.6 Sottotitoli e trascrizione

Esporti i sottotitoli nell'editor dello script (pulsante **SCRIPT**) con **TEXT EXPORT**. Sono disponibili SubRip (.srt), WebVTT (.vtt), testo semplice (.txt) e JSON (Podcast 2.0). Nello stesso menu ci sono due opzioni. **Nomi degli interlocutori** (attivo di fabbrica) scrive i nomi degli interlocutori nel testo semplice e nei sottotitoli: in SubRip prima del testo quando inizia un altro interlocutore, in WebVTT come contrassegno dell'interlocutore per ogni sottotitolo. I sottotitoli nominano gli interlocutori solo se ce n'è più di uno. **Indicazioni temporali nel testo** (disattivo di fabbrica) mette l'orario davanti a ogni paragrafo del testo semplice, per esempio `[00:01:35]`. I paragrafi sono gli stessi dell'editor dello script. Il testo delle take e delle tracce silenziate non viene inserito nel file, nemmeno quando una traccia è muta per il solo di un'altra. Il menu indica le tracce interessate prima dell'esportazione.

### 12.7 Esportare solo un intervallo

Invece dell'intero progetto puoi esportare l'intervallo nel righello ([sezione 4.3](#k4-3)):

1.  Imposta un intervallo nel righello.
2.  Nella finestra di esportazione, nel gruppo **INTERVALLO**, metti la spunta “Solo l'intervallo nel righello: ...”. Dopo sono indicati inizio e fine dell'intervallo come tempo a partire dal timecode iniziale. Se **LOOP** è attivo, la spunta è già messa.
3.  Fai clic su **EXPORT**.

Se non è impostato alcun intervallo, la casella dice “Solo un intervallo (imposta prima un intervallo nel righello)” e non si può selezionare.

- Un intervallo fornisce solo audio. {{Video, MXF, lista di montaggio e AAF sono allora bloccati, perché descrivono l'intero progetto.}{Il video è allora bloccato, perché richiede l'intero progetto.}}
- Viene tagliato il mix finito, cioè esattamente ciò che senti in quel punto, compresa una coda di riverbero che inizia prima dell'intervallo. Oltre la fine dell'intervallo non si sente alcuna coda.
- Loudness e normalizzazione si riferiscono all'intero programma, non al segmento. Il messaggio dopo l'esportazione lo ricorda.
- Il nome del mix e dello stem voce contiene l'intervallo, per esempio `_range-10h00m05s-10h00m35s`. Così una consegna parziale non sembra mai quella completa.
- **Ogni traccia separatamente** e l'elenco musiche considerano solo l'intervallo.

{{Un'esportazione tramite Stream Deck o OSC fornisce sempre l'intero progetto, anche se nel righello è impostato un intervallo.

}{}}{{### 12.8 Per altri programmi: lista di montaggio, AAF ed elenco musiche}{### 12.8 Per altri programmi: elenco musiche e dati cart}}

Nel gruppo **PER ALTRI PROGRAMMI** scegli gli allegati alla consegna.

| Casella                                        | Risultato                                                                               | Requisito                           |
|------------------------------------------------|-----------------------------------------------------------------------------------------|-------------------------------------|
{{| Lista di montaggio per altre DAW (AES31, .adl) | Lista di montaggio per aprire il progetto in un'altra DAW                               | Progetto salvato, nessun intervallo |
| Elenco musiche (CSV e PDF)                     | Elenco di tutti i brani musicali come tabella (CSV) e come PDF                          | almeno un brano musicale            |
}{| Elenco musiche (CSV)                           | Elenco di tutti i brani musicali come tabella (CSV)                                     | almeno un brano musicale            |
}}{{| Progetto per altre DAW con media (AAF, .aaf)   | File AAF con tutte le tracce e le regioni più una cartella con le copie dei file audio     | Progetto salvato, nessun intervallo |
}{}}| Dati cart per l'automazione radio (nel WAV del mix) | Dati cart nel file WAV del mix | **Mix audio** {{come WAV o MP2 (.wav)}{come WAV}} |

{{**Progetto con media (AAF):** vengono creati il file `<Nome>.aaf` e accanto la cartella `<Nome>_AAF_Media` con le copie dei file audio usati. L'AAF rimanda a queste copie, quindi la cartella di consegna è completa.

L'AAF contiene:

- ogni traccia con le sue regioni: posizione, punto di ingresso nel file sorgente e lunghezza;
- il livello delle regioni compresa la linea di clip gain;
- dissolvenze e dissolvenze incrociate;
- timecode iniziale e frame rate del progetto.

Le tracce stereo vengono scritte come due tracce mono (sinistra e destra). Le forme di dissolvenza che AAF non conosce escono come dissolvenze lineari.

Nell'AAF non ci sono fader, pan, automazione, plug-in e l'elaborazione integrata (moduli audio). Il mix si fa nel programma che riceve il file. Mancano le regioni silenziate e le regioni con una frequenza di campionamento diversa da quella del progetto. Ciò che è stato escluso o adattato è indicato nel messaggio dopo l'esportazione, per esempio “AAF scritto - 2 regioni escluse (mute, non salvate o con altra frequenza di campionamento)”. Se il progetto non è ancora salvato, compare “Salva prima il progetto: l'AAF rimanda ai suoi file audio.”

}{}}**Elenco musiche:** elenca ogni brano musicale in ordine cronologico, per esempio per la dichiarazione a una società di gestione collettiva. Viene contata ogni regione su una traccia con il ruolo Musica. Le tracce mute o disattivate e le regioni silenziate vengono escluse. Silenziamenti tramite automazione, il solo di altre tracce e i punti coperti da altre regioni non vengono considerati. Nel dubbio l'elenco può quindi contenere un brano in più di quanto si sente.

| Colonna                                                              | Contenuto                                                                  |
|----------------------------------------------------------------------|----------------------------------------------------------------------------|
| N.                                                                   | Numero progressivo                                                         |
| Titolo, Interprete, Compositore, Editore, Album, ISRC, Copyright     | Dati dal file musicale. Se manca il titolo, compare il nome del file       |
| File sorgente                                                        | Nome del file importato                                                    |
| Traccia                                                              | Nome della traccia                                                         |
| Inizio, Fine                                                         | Timecode a partire dal timecode iniziale del progetto                      |
| Durata                                                               | Minuti:secondi                                                             |

L'app legge i dati dal file {{durante l'importazione di un file audio e durante l'importazione AAF, per}{durante l'importazione di un file audio, per}} esempio dai tag ID3 di un MP3 o dai dati di un file M4A, AIFF o WAV. I dati restano sulla regione, anche se il file nel progetto è stato convertito in un altro formato. Le modifiche successive al file originale non raggiungono il progetto.

{{Vengono creati `<Nome>_music_report.csv` e `<Nome>_music_report.pdf`. Il file CSV usa il punto e virgola e si apre nei comuni programmi di fogli di calcolo con le lettere accentate corrette. Il PDF in formato A4 orizzontale indica in alto il numero dei brani musicali e la loro durata complessiva, per esempio “Brani musicali: 4, totale 3:12”. }{Viene creato `<Nome>_music_report.csv`. Il file usa il punto e virgola e si apre nei comuni programmi di fogli di calcolo con le lettere accentate corrette. La versione PDF la scrive l'app per Mac. }}L'elenco musiche non richiede un progetto salvato. Con un intervallo ([sezione 12.7](#k12-7)) contiene solo i brani nell'intervallo, accorciati all'intervallo. Se il progetto non contiene musica, non viene scritto alcun file e il messaggio dopo l'esportazione lo indica.

**Dati cart per l'automazione radio:** molti sistemi di automazione radio leggono titolo, identificativo e periodo di messa in onda direttamente dal file WAV (cart chunk secondo AES46). Inserisci i dati in **PROGETTO...** \> AUTOMAZIONE RADIO (CART) ([sezione 15.3](#k15-3)). Con la casella attiva vengono scritti nel file del mix, non negli stem. I marker con un identificativo cart ([sezione 4.5](#k4-5)) vengono aggiunti come timer, al massimo otto. Il messaggio dopo l'esportazione li indica.

### 12.9 Coda di esportazione

Con la coda crei più esportazioni con impostazioni diverse e le fai eseguire una dopo l'altra, per esempio {{un mix WAV, un mix MP3 e un MXF}{un mix WAV e un mix AAC}}.

1.  Nella finestra di esportazione scegli le impostazioni per la prima esportazione e fai clic su **Aggiungi alla coda**. Si apre la finestra **Coda di esportazione**, la finestra di esportazione resta aperta.
2.  Cambia le impostazioni per l'esportazione successiva e fai di nuovo clic su **Aggiungi alla coda**.
3.  Nella finestra **Coda di esportazione** fai clic su **Avvia coda**.

Puoi aprire la finestra in qualsiasi momento con File \> **Coda di esportazione...**. Ogni lavoro mostra nome, uscite e cartella di destinazione e il suo stato: in attesa, in corso, completato, completato con avvisi, non riuscito o annullato. **Rimuovi** elimina il lavoro scelto, **Rimuovi completati** tutti quelli che non sono più in attesa. Alla fine l'app segnala “Coda di esportazione terminata: ... eseguiti, ... non eseguiti.”

- Vengono salvate le impostazioni della finestra di esportazione: uscite e formati, nome, destinazione, normalizzazione, gamma di loudness e un intervallo scelto. Durante l'elaborazione si calcola ogni volta con lo stato attuale del progetto. Ogni lavoro fornisce gli stessi file della stessa esportazione tramite **EXPORT**.
- Se **Destinazione** è su “Chiedi a ogni esportazione”, un lavoro usa l'ultima cartella di esportazione usata. Non viene chiesto nulla.
- Se la cartella di destinazione di un lavoro non è raggiungibile, il lavoro viene saltato con “non riuscito: destinazione non raggiungibile” e gli altri proseguono.

### 12.10 Esportare una regione come file

{{Un clic destro su una regione e **Esporta regione come file...** salva l'audio di questa regione come file a sé. Nome del file e cartella si scelgono nella finestra successiva. Vengono proposti il nome della regione e l'ultima cartella di esportazione usata.}{Tieni premuto il dito su una regione e scegli **Esporta regione come file...**. L'app salva l'audio di questa regione come file a sé. La cartella si sceglie nella finestra successiva, il file prende il nome della regione. Funziona anche senza abbonamento.}}

- Viene esportato l'audio che si sente nella regione, cioè entro i suoi limiti nella timeline.
- Formato: WAV 24 bit alla frequenza di campionamento della regione. Una regione mono resta mono.
- Clip gain, dissolvenze ed elaborazione della traccia non vengono inclusi. Se ti serve il risultato sonoro, esporta con **Ogni traccia separatamente** e un intervallo ([sezione 12.7](#k12-7)) oppure usa Renderizza sul posto ([sezione 12.11](#k12-11)).
- Il file porta un timestamp BWF con la posizione della regione nella timeline, a partire dal timecode iniziale del progetto.

### 12.11 Renderizza sul posto

Renderizza sul posto calcola una traccia {{con channel strip e insert in una nuova traccia audio.}{con i moduli audio in una nuova traccia audio. La funzione fa parte dell'abbonamento ([sezione 1.4](#k1-4)).}} Così risparmi potenza di calcolo o fissi un risultato sonoro. La funzione esiste solo in modalità Manual.

1.  Clic destro sull'intestazione della traccia e scegli **Renderizza sul posto...**.
2.  Nella finestra **Renderizza sul posto** imposta:
    - **Nome della nuova traccia:** è proposto il nome della traccia con l'estensione `.rnd`.
    - **Renderizza:** **Channel strip e insert** o **Uscita traccia con fader e pan**.
    - **Traccia sorgente:** **Disattiva** (impostazione predefinita), **Silenzia** o **Mantieni**.
3.  Fai clic su **Renderizza**.

La nuova traccia viene creata direttamente sotto la traccia sorgente. {{Non ha ruolo, insert né moduli audio,}{Non ha ruolo né moduli audio,}} perché il suono è già nel file. L'operazione è un singolo passo di annullamento.

| Renderizza                     | Cosa viene calcolato                              | Nuova traccia                                                                                                      |
|--------------------------------|---------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| Channel strip e insert         | Segnale prima del fader                           | Riprende fader, pan, automazione, send, uscita, VCA e Link della traccia sorgente e suona quindi come questa        |
| Uscita traccia con fader e pan | Uscita della traccia con fader, pan e automazione | Fader a 0 dB, pan al centro, nessuna automazione. Uscita e send come nella traccia sorgente                        |

Se sulla traccia hai selezionato un intervallo di tempo ([sezione 6.3](#k6-3)), viene renderizzato solo questo intervallo. La finestra lo indica e la riga **Traccia sorgente** si chiama allora **Regioni nell'intervallo sulla traccia sorgente**: solo le regioni nell'intervallo vengono disattivate o silenziate.

La traccia deve essere attiva e udibile, quindi non in mute, e il solo sulle altre tracce deve essere disattivato. Se una traccia mono diventa stereo attraverso il suo channel strip e il suo pan non è al centro, renderizza l'uscita della traccia. In questo caso l'app lo segnala.

### 12.12 Andamento della loudness

L'andamento della loudness mostra, come corsia propria “LOUDNESS” sotto le tracce e le corsie dei bus, quanto è forte nel tempo il mix renderizzato. Lo attivi e disattivi con Vista \> **Andamento della loudness**; per impostazione predefinita è visibile. L'impostazione resta dopo un riavvio.

- Viene misurato il mix che scrive l'esportazione, non l'ascolto in corso. Prima del primo **AUTO MIX** o della prima esportazione e dopo ogni modifica che rende superato il mix, la corsia è grigia e mostra “AUTO MIX o l'esportazione misurano il mix”.
- La linea blu è la loudness momentanea (Momentary, 400 ms), quella bianca la loudness a breve termine (Short-Term, 3 s), misurate ogni 100 ms secondo EBU R128.
- A sinistra ci sono la loudness integrata dell'intero programma e il valore obiettivo del profilo di loudness.
- La linea verde indica il valore obiettivo, la fascia verde la tolleranza di 1 LU sopra e sotto. La linea rossa si trova 5 LU sopra l'obiettivo. I punti in cui la loudness a breve termine la supera hanno lo sfondo rosso.

{{## 13 Registrazione remota, videocamera virtuale e cue

Nella registrazione remota lo speaker si trova in un altro luogo ed è collegato tramite un servizio via browser o di videoconferenza. Per questo voyzSESSION PRO include un proprio dispositivo audio virtuale e una videocamera virtuale. Lo speaker vede la tua immagine, sente il video e la regia e parla direttamente nella tua traccia di registrazione.

### 13.1 Configurazione una tantum

1.  **Installare il driver audio:** Impostazioni \> Audio/video..., lì nel dispositivo audio virtuale fai clic su **Installa**. Poi riavvia l'app. Si creano due dispositivi: voyzSESSION Send (uscita dall'app) e voyzSESSION Return (ingresso nell'app). Per rimuoverlo, fai clic su **Rimuovi** nello stesso punto.
2.  **Installare la videocamera:** nel menu dell'app scegli **Installa videocamera virtuale...**. L'app deve trovarsi nella cartella Applicazioni. macOS richiede un'autorizzazione in Impostazioni di Sistema \> Generali \> Elementi login ed estensioni \> Estensioni per fotocamere. In alcuni casi è necessario un riavvio. **Stato videocamera virtuale...** indica se la videocamera è attiva. Per rimuoverla: **Rimuovi videocamera virtuale...** nel menu dell'app.
3.  Nelle impostazioni A/V attiva **Videocamera virtuale (video ai browser)**.


### 13.2 Svolgere una sessione

1.  Nel servizio di videoconferenza o via browser (per esempio SessionLink PRO, Zoom o Teams) imposta: microfono = voyzSESSION Send, altoparlante = voyzSESSION Return, videocamera = voyzSESSION.
2.  In voyzSESSION PRO assegna la traccia voce all'ingresso voyzSESSION Return L (o R).
3.  Nel mixer, sul channel strip **CUE**, misura la latenza con **MISURA**. L'app invia un tono di prova a basso volume allo speaker e lo cerca nel percorso di ritorno. Il risultato viene mostrato in millisecondi.
4.  Registra come di consueto ([capitolo 4](#k4)).
5.  **Dopo la registrazione:** clic destro sul take \> **Allinea alla latenza del collegamento**. Il take viene spostato in avanti del ritardo misurato e si trova di nuovo in sincrono con l'immagine.

### 13.3 Cue: cosa sente lo speaker

Il percorso cue verso lo speaker contiene l'audio del video e delle tracce contributi, i take precedenti e il talkback. La voce dal vivo dello speaker non viene rimandata indietro, così lo speaker non si sente in ritardo.

- **TALK** nel channel strip **CUE** attiva il microfono del talkback, solo da fermo. Il talkback non si sente mai dai propri altoparlanti.
- Il fader cue regola il volume verso lo speaker (da -48 a +6 dB). L'invio avviene a -23 LUFS.
- Durante la normale riproduzione il percorso di ritorno si sente solo se sulla traccia è attivo il tasto I (ascolto ingresso). Durante la registrazione è sempre udibile.

### 13.4 Finestra cabina e finestra video

Per uno speaker nella tua cabina c'è la finestra cabina (Finestra \> Finestra cabina, Cmd+Shift+B). Viene mostrata su un monitor collegato via HDMI ed è quindi senza ritardo. A sinistra c'è il prompter, a destra l'immagine con il timecode, durante la registrazione compare una cornice rossa. La finestra video (Finestra \> Finestra video, Cmd+9) mostra solo il video senza cornice. In Finestra \> Video su scegli dove compare (automaticamente, su uno schermo esterno o come finestra) e mostri il timecode. L'immagine o la vista della cabina si può inviare anche a un dispositivo video ([sezione 13.5](#k13-5)).

### 13.5 Inviare l'immagine a un dispositivo video

voyzSESSION PRO può inviare l'immagine tramite un dispositivo video di Blackmagic Design, per esempio a un monitor di controllo o al monitor nella cabina dello speaker. L'uscita è stata verificata con l'UltraStudio Express Monitor 3G. L'audio continua a passare dalla tua interfaccia.

**Configurazione**

1.  Scarica “Desktop Video” nella versione 16 o successiva dalla pagina di assistenza di Blackmagic Design e installalo. Controlla quale versione di macOS richiede il driver: può essere più recente di quella necessaria per voyzSESSION PRO.
2.  macOS segnala poi le nuove estensioni. Apri Impostazioni di Sistema \> Generali \> Elementi login ed estensioni, scegli in “Estensioni” il pannello “Per categoria” e attiva le voci di Blackmagic. Sono più di una, e la successiva può comparire solo dopo che hai attivato la precedente.
3.  Collega il dispositivo con un cavo Thunderbolt. Un semplice cavo di ricarica USB-C entra nella presa ma non basta: l'app non trova il dispositivo.

**Attivazione:** apri Impostazioni \> Audio/video... e scegli nella sezione **HARDWARE VIDEO**, in **CONTENUTO**, che cosa mostra il dispositivo. La stessa scelta si trova nel menu Finestra \> Video su \> Hardware video.

- **Solo immagine:** il video a schermo pieno, senza sovrimpressioni. Durante il pre-roll scorre lo streamer, se è attivato ([sezione 4.2](#k4-2)).
- **Immagine e timecode:** il video in grande, con sotto una striscia che mostra il timecode. Diventa rosso durante il pre-roll e la registrazione.
- **Cabina (prompter, immagine, timecode):** la vista della finestra cabina, con il prompter a sinistra, l'immagine con il timecode a destra e una cornice rossa durante la registrazione.
- **FORMATO:** il formato accettato dal tuo monitor. 1080p50 va bene per materiale a 25 e a 50 fotogrammi al secondo. Con materiale a 23,976 o 24 fotogrammi scegli il formato con lo stesso frame rate, altrimenti i fotogrammi si ripetono in modo irregolare.
- **SFASAMENTO DELL'IMMAGINE:** molti monitor mostrano l'immagine in ritardo. Scegli un valore con l'indicazione “prima” finché immagine e suono coincidono.

Le impostazioni valgono per il Mac, non per il progetto, e restano dopo un riavvio. Se scolleghi il dispositivo, l'app continua a funzionare; quando lo ricolleghi, l'immagine ritorna.

**La voce è in grigio:** il motivo è indicato accanto. O manca il driver, o è troppo vecchio (serve Desktop Video 16 o successivo), oppure non è collegato alcun dispositivo. Se l'app segnala “Il dispositivo video è utilizzato da un'altra applicazione.”, interrompi lì l'uscita video.

## 14 Controllo esterno: Stream Deck, superfici di controllo, OSC

voyzSESSION PRO si può comandare con un Elgato Stream Deck, una superficie di controllo Mackie Control o via OSC. È utile, per esempio, quando uno speaker lavora da solo in cabina.

### 14.1 Stream Deck

1.  Nel menu dell'app scegli **Stream Deck: installa plug-in...**. Il software Elgato acquisisce il plug-in.
2.  In **Stream Deck: carica layout** scegli il modello adatto: Stream Deck (15 tasti), Stream Deck MK.2 (15 tasti), Stream Deck Mini (6 tasti), Stream Deck XL (32 tasti) o Stream Deck + (manopole).
3.  Nelle impostazioni A/V attiva **Controllo remoto OSC**. Il plug-in comunica con l'app tramite OSC.

I tasti mostrano lo stato dell'app, per esempio on/off o i valori correnti. I tasti del channel strip sono nello stesso ordine del mixer e commutano anche le tracce contributi.

### 14.2 Superficie Mackie Control (MCU)

Nelle impostazioni A/V, in **CONTROLLER FADER MCU (MIDI)**, scegli la porta MIDI della tua superficie. L'indicazione **IN RICEZIONE** mostra che arrivano dati dalla superficie.

| Elemento della superficie           | Funzione                                                   |
|-------------------------------------|------------------------------------------------------------|
| 8 fader (sensibili al tocco)        | Volume dei canali, come il fader sullo schermo             |
| V-Pot, pressione del V-Pot          | Pan, pan al centro                                         |
| REC, SOLO, MUTE, SELECT             | Per canale (REC sulle tracce, non sui bus)                    |
| PLAY, STOP, RECORD                  | Trasporto (STOP da fermo salta all'inizio)                 |
| CYCLE                               | Loop                                                       |
| Riavvolgimento, avanzamento rapido  | Avvolgimento                                               |
| BANK, CHANNEL                       | Sposta il banco di fader di 8 o di 1 canale                |

Il banco di fader contiene prima le tracce, poi i tuoi gruppi e bus AUX, i fader VCA, i gruppi VOICE e IT, se presenti, e infine il master. Il display del timecode della superficie segue la riproduzione.

### 14.3 OSC e display nel browser

- **OSC:** con **Controllo remoto OSC** l'app riceve sulla porta 8000. Nell'impostazione predefinita accetta solo comandi da programmi sullo stesso computer, per esempio dallo Stream Deck. Per una superficie di controllo o uno script su un altro computer attiva **Accetta OSC da altri computer**. In questo caso qualsiasi dispositivo nella rete può controllare l'app, perché OSC non ha password. L'interruttore ha effetto subito e si può usare solo con il controllo remoto OSC attivo. Se OSC era già attivo prima dell'aggiornamento alla versione 2.1, la ricezione dalla rete resta attiva.
- **Risposte:** l'app restituisce gli stati, nell'impostazione predefinita a 127.0.0.1:9000 (modificabile in **RISPOSTA OSC A**, per esempio `192.168.1.42:9000` per un altro computer).
- Via OSC sono accessibili trasporto, funzioni di traccia (arm, solo, mute, modalità di automazione, polarità), montaggio, marker, viste, mono e dim dell'ascolto, **AUTO MIX**, salvataggio, esportazione e talkback. Un'esportazione via OSC fornisce sempre l'intero progetto ([sezione 12.7](#k12-7)). Su una console OSC con banco di fader, i fader VCA si trovano dopo i bus AUX, con fader, mute, solo e nome.
- **Display della superficie di controllo nel browser:** attiva **Display della superficie di controllo (web)**, copia gli indirizzi con **COPIA URL** e aprili su un tablet o su un secondo computer nella stessa rete (porta 8422, con chiave di accesso nell'indirizzo). La connessione non è cifrata: chi può leggere il traffico di rete vede la chiave di accesso e può aprire anch'esso i display. Progetto e mix non si possono modificare in questo modo, solo visualizzare; il riquadro touch può inoltre scorrere e ingrandire la vista della timeline.

}{}}## 15 Impostazioni, progetti, salvataggio e ripristino

### 15.1 Impostazioni > Generale{{ (Cmd+,)}{}}

| Riga                 | Funzione                                                                                                                            |
|----------------------|-------------------------------------------------------------------------------------------------------------------------------------|
| Lingua               | Automatico (lingua di sistema), Deutsch, English, Français, Español, Italiano, Português. La modifica ha effetto al prossimo avvio. |
| Lingua del prompter  | Lingua in cui il riconoscimento vocale segue il testo                                                                               |
| Controllo livello    | “Mostra il controllo livello all'avvio” on o off. Disattivato nell'impostazione predefinita.                                        |
| Trascrizione         | “Trascrivi automaticamente le registrazioni” on o off. {{Disattivato nell'impostazione predefinita:}{Richiede il modello vocale. Disattivato nell'impostazione predefinita:}} l'app trascrive allora appena l'editor dello script è visibile o una funzione ha bisogno del testo ([sezione 5.2](#k5-2)). |
| Lingua della trascrizione | **Automatico (rileva)** o una lingua fissa. Vale per le registrazioni trascritte in seguito. |
| Suggerimenti         | “Mostra di nuovo i suggerimenti” mostra di nuovo gli avvisi che compaiono una sola volta                                            |
| Backup del progetto  | Quante versioni precedenti del file di progetto vengono conservate: Disattivato, 3, 5, 10, 20 o 50. Nell'impostazione predefinita 10 ([sezione 15.4](#k15-4)) |

Direttamente nel menu Impostazioni si trova l'interruttore **Dissolvenza incrociata in sovrapposizione** (attivo nell'impostazione predefinita, vedi [capitolo 6](#k6)).

### 15.2 Impostazioni > Audio/video (pulsante A/V...)

La finestra è suddivisa nei gruppi {{**DISPOSITIVO AUDIO**, **HARDWARE VIDEO**, **INSTRADAMENTO**, **ASCOLTO E REGISTRAZIONE** e **CONTROLLO**.}{**DISPOSITIVO AUDIO**, **INSTRADAMENTO** e **ASCOLTO E REGISTRAZIONE**.}}

{{- **USCITA e INGRESSO:** dispositivo di uscita e di ingresso, selezionabili indipendentemente l'uno dall'altro, per esempio un microfono USB insieme a un'interfaccia.}{- **USCITA e INGRESSO:** il dispositivo lo stabilisce iPadOS. Un'interfaccia, un microfono USB o una cuffia collegati vengono usati automaticamente.}}
- **FREQUENZA DI CAMPIONAMENTO e DIMENSIONE BUFFER:** dimensione del buffer da 32 a 1024 campioni. Un buffer piccolo riduce il ritardo in cuffia, ma aumenta il carico di calcolo. Sotto è indicato il ritardo complessivo misurato (“Andata e ritorno ... ms”).
{{- **HARDWARE VIDEO:** uscita dell'immagine tramite un dispositivo video di Blackmagic Design, con **DISPOSITIVO**, **CONTENUTO**, **FORMATO** e **SFASAMENTO DELL'IMMAGINE** ([sezione 13.5](#k13-5)). Se manca il driver, qui compare solo il relativo avviso.
}{}}- **Ascolto hardware diretto (monitor software muto):** lascialo attivo se ti ascolti tramite l'interfaccia (impostazione predefinita). L'ascolto via software è allora muto, così non ti senti due volte.
- **RITARDO DI REGISTRAZIONE:** sposta i nuovi take di alcuni campioni, se l'interfaccia li registra sfasati.
{{- **Ascolto a bassa latenza - sulle tracce armate / in ascolto:** riduce il ritardo di ascolto durante la registrazione. Sulle tracce armate e in ascolto i plug-in vengono esclusi non appena il loro ritardo complessivo supera il valore **Limite** (da 0 a 30 ms, impostazione predefinita 5 ms). Questi plug-in vengono segnati in arancione. Inoltre queste tracce escono dalla compensazione della latenza dei gruppi e dei bus AUX, così il loro ingresso si sente senza ritardo aggiuntivo. L'esportazione non ne è influenzata. Dopo ogni avvio l'interruttore è disattivato. L'app ricorda il valore **Limite**.
- **Inoltre:** superficie MCU, dispositivo audio virtuale, display della superficie di controllo nel browser, OSC e videocamera virtuale ([capitoli 13](#k13) e 14).

}{- **Ascolto a bassa latenza - sulle tracce armate / in ascolto:** riduce il ritardo di ascolto durante la registrazione. Le tracce armate e in ascolto escono allora dalla compensazione della latenza dei gruppi e dei bus AUX. L'esportazione non ne è influenzata. Dopo ogni avvio l'interruttore è disattivato.

}}### 15.3 Impostazioni del progetto (pulsante PROGETTO...)

Le modifiche hanno effetto subito.

- **AUDIO, Frequenza di campionamento:** la frequenza di campionamento è determinata dal progetto, non dall'interfaccia. In un progetto vuoto la imposti direttamente. Se il progetto contiene già materiale, scegli **Salva copia con altra frequenza di campionamento**. L'app converte allora una copia, l'originale resta invariato.
- **TEMPO E IMMAGINE:** frame rate (da 23,976 a 60 fps, anche drop frame), timecode iniziale (scelta rapida 00:00:00:00 o 10:00:00:00) e **Prendi dal video**. Se il frame rate del video è diverso, viene mostrato in rosso.
- **LOUDNESS:** profilo di loudness e stile di mix ([sezione 7.1](#k7-1)).
- **EPISODIO:** dati per i podcast ([sezione 12.5](#k12-5)).
- **AUTOMAZIONE RADIO (CART):** ID del cut, categoria, classificazione, ID cliente, ultime parole, indirizzo web e periodo di messa in onda. Senza data l'elemento vale da subito e non scade. Titolo, autore e commento vengono dall'episodio. I dati vengono scritti nel file solo se la casella **Dati cart** è attiva nell'esportazione ([sezione 12.8](#k12-8)).

### 15.4 Salvataggio, modelli, ripristino

- {{Salva con Cmd+S, Salva con nome con Cmd+Shift+S oppure tramite il pulsante **FILE**. Un progetto è una cartella con l'estensione `.voyz`.}{Salva e Salva con nome si trovano nel menu **FILE**. Un progetto ha l'estensione `.voyz` e si trova nella cartella `Projects` dell'app. Nell'app File la trovi in **Su iPad** \> **voyzSESSION**. I progetti che metti lì compaiono in **FILE** \> **Apri progetto...**.}} I progetti delle versioni fino alla 2.2.0 terminano in `.satkproj`; l'app continua ad aprirli e ne mantiene l'estensione al salvataggio. Quelle versioni precedenti non possono aprire `.voyz`. Le registrazioni vengono salvate direttamente nella sottocartella `audio` del progetto salvato. Per questo conviene salvare un nuovo progetto prima della prima registrazione. Il progetto ricorda anche la posizione della testina; alla successiva apertura si trova di nuovo nello stesso punto.
- **Backup del progetto:** a ogni salvataggio l'app archivia il file di progetto salvato fino a quel momento nella sottocartella `Backups` del progetto. Si tratta solo del file di progetto, senza audio. Quanti backup conservare lo imposti in Impostazioni \> **Generale...** (impostazione predefinita 10). Quando il numero è raggiunto, il backup più vecchio viene eliminato.
- **Tornare a una versione precedente:** nel pulsante **FILE**, **Torna alla versione salvata** apre il progetto come è stato salvato l'ultima volta. Tutte le modifiche dall'ultimo salvataggio vanno perse e questo non si può annullare. In **Torna a un backup** ci sono i backup con data e ora, il più recente per primo. Il backup scelto viene aperto, il progetto salvato resta invariato finché non salvi. Dopo il salvataggio diventa esso stesso un backup. Entrambi i comandi chiedono conferma e sono disponibili solo con un progetto salvato.
- {{Cmd+S durante un **AUTO MIX** viene messo in coda ed eseguito al termine.}{Un salvataggio durante un **AUTO MIX** viene messo in coda ed eseguito al termine.}}
- **Modelli:** **FILE** \> **Salva l'attuale come modello...** {{salva tracce, impostazioni, insert, profilo}{salva tracce, impostazioni, profilo}} e testo del prompter, ma non registrazioni, video, capitoli e marker. I valori dei moduli audio impostati a mano vengono salvati, compresi quelli dell'EQ. Resta fuori ciò che AUTO MIX ha calcolato dall'audio, così come la velocità di riproduzione e la modalità Shuffle. Crei poi i nuovi progetti con **FILE** \> **Nuovo da modello**. Nel modello le tracce contributi mantengono il loro ruolo e la loro assegnazione alle tracce audio del video. Alla successiva importazione di un video l'app riempie queste tracce ([sezione 3.4](#k3-4)). Anche la destinazione di esportazione viene salvata nel modello.{{}{ Un modello tuo lo rimuovi con **FILE** \> **Elimina modello**.}}
- **Salvataggio automatico:** in caso di modifiche l'app salva ogni 30 secondi uno stato di ripristino. Dopo un crash lo propone al successivo avvio. **Ripristina** apre questo stato, **Scarta** {{lo sposta nel Cestino. **Più tardi** o Esc lo lascia}{lo elimina. **Più tardi** lo lascia}} al suo posto, e l'app lo chiede di nuovo al successivo avvio. Se ci sono più stati, un'unica finestra li elenca tutti con nome del progetto e ora; il più recente è selezionato.
- **Registrazione interrotta:** se una registrazione in corso è stata interrotta da un crash, alla successiva apertura l'app segnala “Trovata registrazione interrotta”. **Ripristina** la crea come take, {{**Scarta** sposta i file nel Cestino. **Più tardi**, Esc o la chiusura}{**Scarta** rimuove i file. **Più tardi** o la chiusura}} della finestra li lasciano invariati, e l'app chiede di nuovo alla successiva apertura.
{{- **Uscire:** se ci sono modifiche non salvate, l'app chiede se salvare, scartare o annullare. La stessa domanda compare con Nuovo e Apri.}{- **Uscire dall'app:** se passi a un'altra app, voyzSESSION PRO salva lo stato automaticamente. Anche se nel frattempo iPadOS ha chiuso l'app, al successivo avvio si riapre lo stesso progetto, comprese le modifiche non salvate. Registrazione e riproduzione continuano in background. Con Nuovo e Apri l'app chiede se salvare o scartare le modifiche non salvate.}}
- **Sessioni:** {{il campo con il nome del progetto nella barra superiore apre l'elenco delle sessioni.}{il simbolo dell'elenco nella barra superiore apre l'elenco delle sessioni.}} Ogni progetto aperto si aggiunge da solo, fino a 100 progetti. Un clic su un altro progetto salva quello aperto e passa all'altro{{; con Ctrl+Tab e Ctrl+Maiusc+Tab si va alla sessione successiva e precedente.}{.}} Accanto a ogni progetto si vede se è esportato, modificato dopo l'esportazione o non ancora esportato. **Aggiungi progetto alle sessioni...** aggiunge un progetto, **Rimuovi dalle sessioni** lo toglie solo dall'elenco; i file restano.

{{}{### 15.9 Passare al Mac

Un progetto creato su iPad si può continuare in voyzSESSION PRO sul Mac, con tutte le tracce, i tagli e le impostazioni. Per il passaggio non serve un abbonamento su iPad.

1.  Scegli **FILE** \> **Passa al Mac...**. L'app salva il progetto e apre la finestra di condivisione.
2.  Scegli come trasferirlo, per esempio AirDrop o **Salva su File** (iCloud Drive, chiavetta USB).
3.  Apri il progetto in voyzSESSION PRO sul Mac.

Se il progetto contiene un video, questo viene trasferito come secondo file. Sul Mac lascia progetto e video nella stessa cartella, così l'app trova il video. Il progetto su iPad resta com'è.

Sul Mac deve essere installata una versione aggiornata di voyzSESSION PRO.

}}### 15.5 Impostazioni > Comandi da tastiera (Alt+K)

In Impostazioni \> **Comandi da tastiera...** assegni i tasti dell'app come preferisci. La finestra **Comandi da tastiera** elenca i comandi ordinati per aree, per esempio Trasporto, Modifica, File e Vista. Accanto a ogni comando ci sono i suoi tasti.

- **Aggiungere un tasto:** fai clic sul segno più accanto al comando e premi il tasto o la combinazione di tasti desiderata.
- **Cambiare o rimuovere un tasto:** fai clic sul tasto e scegli **Cambia questo tasto** o **Rimuovi questo tasto**.
- **Conflitti:** se il tasto è già assegnato a un altro comando, l'app chiede se assegnarlo invece al nuovo comando (**Riassegna**).
- **Impostazioni di fabbrica** riporta, dopo una richiesta di conferma, tutti i tasti all'assegnazione di base ([appendice A](#anhang-a)).

L'assegnazione viene salvata subito e vale per tutti i progetti. Un tasto che togli a un comando non attiva più quel comando.

## Appendice

### A Scorciatoie da tastiera

{{}{I tasti valgono con una tastiera collegata. }}La tabella mostra l'impostazione di fabbrica. In Impostazioni \> **Comandi da tastiera...** (Alt+K) puoi cambiare i tasti ([sezione 15.5](#k15-5)). I tasti senza Cmd, Alt o Control non hanno effetto finché è attivo un campo di testo.

| Area       | Tasto                               | Funzione                                                                  |
|------------|-------------------------------------|---------------------------------------------------------------------------|
| Trasporto  | Barra spaziatrice                   | Riproduzione, stop                                                        |
| Trasporto  | Alt+Spazio | Preascolta il taglio ([sezione 6.15](#k6-15))  |
| Trasporto  | R                                   | Avvia o termina la registrazione                                          |
| Trasporto  | L                                   | Loop on o off                                                             |
| Trasporto  | Return, Fine, Home                  | All'inizio, alla fine, alla posizione 0                                   |
| Trasporto  | Virgola, punto                      | 1 secondo indietro o avanti                                               |
| Marker     | Alt+M                               | Imposta un marker                                                         |
| Marker | Cmd+Shift+Return | Imposta un capitolo alla testina |
| Marker     | da 1 a 9, da Shift+1 a Shift+9      | Imposta un marker, salta al marker                                        |
| Marker     | Alt+virgola, Alt+punto              | Marker precedente o successivo                                            |
| Modifica   | Cmd+Z, Cmd+Shift+Z                  | Annulla, ripristina                                                       |
| Modifica   | Cmd+E                               | Dividi                                                                    |
| Modifica   | Cmd+G, Cmd+Shift+G  | Raggruppa regioni, separa il gruppo |
| Modifica   | Cmd+X                               | Taglia                                                                    |
| Modifica   | Cmd+C, Cmd+V, Cmd+D                 | Copia, incolla, duplica                                                   |
| Modifica   | Cmd+A                               | Seleziona tutti i take                                                    |
| Modifica   | Canc o Backspace                    | Elimina la selezione (intervallo di tempo, take o tracce selezionate)     |
| Modifica   | M                                   | Silenzia il take                                                          |
| Modifica   | S                                   | AutoCut                                                                   |
| Modifica | Q, W | Taglia l'inizio fino alla testina, Taglia la fine dalla testina |
| Modifica | Cmd+Alt+1-9 | Riponi la selezione nel raccoglitore 1-9 ([sezione 6.11](#k6-11)) |
| Modifica   | F                                   | Dissolvenza o dissolvenza incrociata                                      |
| Modifica   | I                                   | Importa audio alla testina                                                |
| Modifica   | Cmd+freccia su/giù                  | Sposta il take sulla traccia adiacente, con Shift copia                   |
| Modifica   | Freccia sinistra/destra             | Sposta la selezione di 1 fotogramma, con Shift di 1 secondo               |
| Vista      | Cmd+=, Cmd+Meno                     | Zoom                                                                      |
| Vista      | 0, Z                                | Intero progetto, selezione                                                |
| Vista      | Control+Alt+freccia su/giù          | Altezza traccia                                                           |
| Vista      | Cmd+1, Cmd+2, Cmd+3                 | Video, prompter, editor dello script on/off                               |
| Vista      | Cmd+Alt+freccia su/giù              | Altezza della forma d'onda                                                |
| Mix        | Cmd+M                               | AUTO MIX                                                                  |
| Progetto | Cmd+N, Cmd+O | Nuovo progetto vuoto, apri progetto |
| Progetto   | Cmd+S, Cmd+Shift+S                  | Salva, Salva con nome                                                     |
| Finestra   | Cmd+,                               | Impostazioni \> Generale                                                  |
| Finestra   | Alt+K                               | Impostazioni \> Comandi da tastiera                                       |
{{| Finestra   | Cmd+9                               | Finestra video                                                            |
| Finestra   | Cmd+Shift+B                         | Finestra cabina                                                           |
}{}}| Finestra   | Cmd+Shift+K                         | Capitoli                                                                  |
| Prompter   | Cmd+Più, Cmd+Meno, Cmd+0            | Dimensione del carattere                                                  |
| Aiuto      | Cmd+Shift+/                         | Manuale                                                                   |

### B Glossario

| Termine                           | Significato                                                                               |
|-----------------------------------|-------------------------------------------------------------------------------------------|
| AUTO MIX                          | Mix automatico in modalità Assist                                                         |
| Bus AUX                           | Canale collettore alimentato tramite send, per esempio per un riverbero comune             |
| Bounce                            | Scrivere il mix in un file così come si sente                                             |
| Clip gain                         | Volume direttamente sul take, prima del channel strip                                     |
| Dissolvenza incrociata            | Passaggio sfumato tra due take (crossfade)                                                |
| Ducking                           | Abbassamento automatico di musica o ambiente mentre si parla                              |
| Fader                             | Cursore per il volume                                                                     |
| Gruppo                            | Canale collettore in cui le tracce confluiscono tramite la loro uscita, per esempio VOICE e IT |
{{| Insert                            | Slot per un plug-in nel channel strip                                                     |
}{}}| IT (colonna internazionale)       | Tutti gli elementi tranne la voce: presa diretta, musica, ambiente, effetti               |
| Link                              | Collegamento di tracce i cui fader, mute, solo e armamento per la registrazione reagiscono insieme |
| LRA                               | Gamma di loudness, cioè quanto varia la loudness nel corso del programma                  |
| LUFS, LU                          | Unità di misura della loudness percepita. -23 LUFS è la norma televisiva in Europa.       |
| Presa diretta                     | Audio originale del video, per esempio un'intervista                                      |
| Polarità                          | Orientamento dell'oscillazione. Se invertita, si annulla con l'originale.                 |
| Pre-fader, post-fader             | Prelievo di un send prima o dopo il fader                                                 |
| Pre-roll, post-roll               | Tempo di avvio prima di una registrazione e tempo di coda dopo                            |
| Punch                             | Registrazione solo in un intervallo stabilito, per sostituire un punto                    |
| Reconform                         | Adattamento del progetto a un montaggio video modificato                                  |
| Ruolo                             | Tipo di contenuto di una traccia (voce, musica ecc.), guida l'automatismo                 |
| Armare                            | Preparare una traccia per la registrazione                                                |
| Send                              | Derivazione di un segnale verso un bus AUX, in aggiunta all'uscita                        |
| Sidechain                         | Segnale esterno a cui reagisce {{un plug-in o una banda EQ}{una banda EQ}}                                  |
| Stem                              | Singolo elemento del mix come file separato, per esempio solo la voce                     |
| Punto di sincro                   | Punto segnato in un take, determinante per lo spostamento e il posizionamento             |
| Take, regione                     | Pezzo di audio registrato o importato su una traccia                                      |
| Gruppo di regioni | Regioni che vengono selezionate e modificate insieme{{ (Cmd+G)}{}} |
| True peak (dBTP)                  | Valore di picco massimo effettivo del segnale                                             |
| VCA                               | Fader senza audio proprio che cambia insieme il volume dei suoi membri                    |

### C Risoluzione dei problemi

| Problema                                                          | Soluzione                                                                                                                                                                                  |
|-------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Il Controllo livello mostra “Nessun segnale”                      | {{Controlla il microfono nel Controllo livello e in A/V... \> INGRESSO. Verifica inoltre che macOS consenta l'accesso al microfono (Impostazioni di Sistema \>}{Controlla il collegamento del microfono e l'ingresso nell'intestazione della traccia. Verifica inoltre che iPadOS consenta l'accesso al microfono (Impostazioni \>}} Privacy e sicurezza \> Microfono). |
| REC non avvia la registrazione                                    | Deve essere armata una traccia (R). Senza traccia armata l'app segnala “Nessuna traccia armata”. Un nuovo progetto deve essere prima salvato.                                              |
| La propria voce si sente doppia o con eco                         | La voce arriva contemporaneamente dall'interfaccia e dal software. In A/V... attiva Ascolto hardware diretto oppure disattiva il Direct Monitor sull'interfaccia.                        |
| AUTO MIX non parte                                                | Disattiva il Solo, termina la registrazione in corso, passa alla modalità Assist. Deve esserci almeno un take.                                                                             |
| AUTO MIX è illuminato in blu                                      | Il mix salvato non corrisponde più al progetto. Esegui di nuovo AUTO MIX.                                                                                                                  |
| Messaggio che l'esportazione andrebbe in clipping (modalità Manual) | Abbassa il fader del master o attiva “Normalizza” all'esportazione.                                                                                                                      |
{{| Un plug-in manca nell'elenco                                      | Nel menu dello slot scegli Rianalizza plug-in... Gli strumenti virtuali non vengono mai proposti.                                                                                               |
| Un plug-in fa andare in crash l'app                               | Al successivo avvio il plug-in finisce nella lista di blocco. Dopo un aggiornamento del plug-in esegui una nuova scansione.                                                                |
}{}}| Il prompter non segue la voce                                     | {{Consenti il riconoscimento vocale in macOS e attiva}{Consenti il riconoscimento vocale (Impostazioni \> Privacy e sicurezza \> Riconoscimento vocale) e attiva}} la funzione di dettatura. Con LANG imposta la lingua del testo.                                                                        |
| L'editor dello script resta vuoto                                 | Controlla il ruolo della traccia: vengono trascritte solo le tracce voce e di presa diretta. Un file importato ha spesso “Nessun ruolo”; in quel caso scegli **Presa diretta**. Poi premi Trascrivi, se il pulsante compare ([sezione 5.2](#k5-2)).                                                                                                                              |
{{| La videocamera virtuale non compare                               | L'app deve trovarsi nella cartella Applicazioni. Autorizza l'estensione nelle Impostazioni di Sistema, se necessario riavvia il Mac e in A/V... attiva la videocamera.                      |
| Manca voyzSESSION Send o Return                                   | Installa il driver in A/V... e riavvia l'app.                                                                                                                                              |
| L'hardware video è in grigio o non mostra l'immagine | Il motivo è indicato lì: installa o aggiorna Desktop Video (versione 16 o successiva), attiva le sue estensioni nelle Impostazioni di Sistema, collega il dispositivo con un cavo Thunderbolt. Se un'altra applicazione utilizza il dispositivo, interrompi lì l'uscita video ([sezione 13.5](#k13-5)). |
}{| Il modello vocale non si carica | Controlla la connessione a Internet. Su iPad devono essere liberi circa 720 MB. Poi tocca di nuovo Trascrivi. |
| Un abbonamento non viene riconosciuto | Apri Impostazioni \> Abbonamento... e tocca Ripristina acquisti. Su iPad deve essere attivo l'Apple Account con cui è stato acquistato l'abbonamento. |
}}| Il frame rate è mostrato in rosso                                 | Video e progetto hanno frame rate diversi. In PROGETTO... scegli “Prendi dal video”.                                                                                                       |
| L'esportazione si interrompe: destinazione non raggiungibile     | {{Connetti l'unità del server o nella finestra di esportazione scegli un'altra cartella in Destinazione.}{Nella finestra di esportazione scegli di nuovo la cartella in Destinazione oppure imposta “Chiedi a ogni esportazione”.}}                                                                                    |
{{| Importazione AAF: file multimediali non trovati                  | Fai clic su **Scegli cartella...** e indica la cartella con i media del montaggio. L'app cerca anche nelle sottocartelle.                                                                  |
}{}}| Un take non si può spostare                                       | La sua posizione è bloccata (lucchetto davanti al nome). Con un clic destro disattiva Blocca posizione. |
| Inserisci tempo o Elimina e chiudi lo spazio non fanno nulla      | Trascina prima un intervallo di tempo sulle tracce. Se l'app segnala regioni bloccate, sbloccale. |
| Incolla non inserisce tutto                                       | Sotto la traccia di destinazione mancano tracce per un contenuto su più tracce. Crea altre tracce o incolla più in alto. |
| Sposta al timestamp originale manca o è grigio                    | Il file non ha un timestamp BWF, oppure il timestamp è precedente al timecode iniziale del progetto. Controlla il timecode iniziale in PROGETTO... |
| Reconform: i tempi non corrispondono al timecode iniziale         | Adatta timecode iniziale e frame rate in PROGETTO... alla sequenza ed esegui di nuovo Reconform. |
| Una traccia è sparita dopo l'apertura                             | È nascosta. Una linea blu sotto la traccia precedente indica il punto. Clic destro su un'intestazione di traccia, Mostra tutte le tracce. |
| Una traccia è muta dopo l'eliminazione di un gruppo               | La sua uscita è su Nessuna uscita. Nel channel strip, sotto USCITA, scegli una nuova destinazione o annulla l'eliminazione {{con Cmd+Z}{con Annulla}}. |
| L'app è andata in crash                                           | Al successivo avvio scegli il ripristino. In caso di modifiche l'app salva ogni 30 secondi.                                                                                                |
{{| L'assistenza chiede il registro | Nel menu dell'app voyzSESSION PRO scegli Mostra il registro nel Finder. Il Finder seleziona il file `voyzSESSION.log`. |
}{}}| Più regioni si spostano insieme | Sono raggruppate (anelli di catena davanti al nome). {{Cmd+Shift+G scioglie il gruppo.}{Separale con Modifica \> Separa il gruppo.}}  |
| Lingua dell'interfaccia errata                                    | Scegli Impostazioni \> Generale \> Lingua e riavvia l'app.                                                                                                                                 |

### D Marchi

Tutti i nomi di prodotti e aziende citati in questo manuale sono marchi o marchi registrati dei rispettivi proprietari. Sono citati solo per indicare con che cosa funziona voyzSESSION PRO. La loro menzione non implica alcun legame con queste aziende né alcuna loro approvazione.
