# Domande aperte

## Elettronica
- **Tipo di PCBA (E03), verificato il 25/11:** E73 e LIS2DH12 sono «Standard Only» con X-ray, quindi serve lo Standard. Quanto costa per 2 schede? Dal 7/12 l'E73 è a magazzino (547) e MK2 non si monta più. Per quanto tempo JLC tiene gratis i pezzi in «My Inventory»?
- Corpo di U6 sopra un pad di C7 (~0,05 mm, F11): controllare nel DFM di JLC.
- Componenti interni dell'E73 (induttore DCDC, condensatori): il manuale Ebyte è un PDF cifrato. Finché non si conferma, DCDC spento nel firmware.
- Cella molto scarica (D03): in precondizionamento il caricatore dà ~5 mA e il sistema ne consuma ~5. Serve una modalità risparmio nel firmware?
- Pagina: controllare dall'iPhone vero lo sfarfallio dell'animazione, il layout mobile, le tre scene e la nuova scena del banco di prova (testo SVG ~12 px a 375 px: ingrandire se scomodo). Non verificati su un dispositivo reale.
- Autonomia: ~20 h stimati con 110 mAh (corretto il 24/11); senza MK2 (7/12) ~24–28 h di registrazione mono continua, ~3 giorni d'uso tipico; confermare con il consumo misurato sulla XIAO e sulla scheda vera.
- Batteria: la 381620 (3,8 × 16 × 20 mm, 110 mAh) è la scelta consigliata; trovare un annuncio che dichiari la protezione (PCM) e prenderne 2–3. Con il monolite a 9 mm la 501520 (5 mm) non entra (0,6 + 3,0 + 1,0 + 5,0 + 0,6 = 10,2 mm): resta la 381620. All'arrivo verificare spessore reale, PCM (scheda verde sotto il nastro) e lato del filo +.
- Basetta: lato di appoggio dei contatti (specchio) e polarità dei magneti da verificare col tester; mappatura dei pin XIAO RP2040 secondo la versione di `debugprobe` scelta.
- NAND: la W25N02KVZEIR costa ~10 $; cercare una SPI NAND 2 Gbit WSON-8 8×6 cinese compatibile (XT26G02, DS35Q2GA, FM25S02) e verificarne pin e comandi sul datasheet.
- IO2/IO3 della NAND senza pull-up: verificare sul datasheet Winbond.
- Corrente di carica: tenere R1 = 20 kΩ (50 mA) o passare a 33 kΩ (30 mA)? Con 470 Ω i LED verde e blu sono tenui (~1 mA).
- Land pattern del microfono MSM261 (ereditato dall'impronta EasyEDA; il VM3011 non si monta più) da confrontare col disegno del datasheet; pin 1 dei LED da controllare col tester prima del reflow.

## Sponsor e finanziamenti
- Dettagli solo nei file privati. Domanda aperta: quale produttore scegliere. Novità 3/12: Spark 2026 ora fattibile (import da KiCad e AI ammessi), Aivon quota 5 schede montate, Ebyte sponsor a rimborso.
- Ebyte: cosa chiede l'accordo (contenuti, tempi, tetto del rimborso) e quanto costa anticipare gli E73?
- Spark: iscrizione inviata il 7/12 (partecipa l'utente); licenza CERN-OHL-S confermata come ammessa, domanda al referente Spark non più necessaria.
- Spark, passo 2: «Submit existing project» non mostra notapad_v0.1 perché è «Pending» su OSHWLab. Aspettare l'approvazione oppure chiedere al referente Spark come collegare un progetto in revisione (bozza da preparare)?
- Spark, scadenza: il 31/12 è la «Submission Deadline». Vale per l'iscrizione o per il progetto finito? E il video e le foto (passo 4) quando vanno caricati?
- Spark, coupon: l'avviso «niente coupon dopo l'approvazione del progetto» riguarda l'approvazione Spark o la pubblicazione OSHWLab?
- Il disco di pasta attorno al foro di MK2 manca nei Gerber EasyEDA (KiCad lo ha): irrilevante finché MK2 non è montato.
- Controllo della posta: verificare il primo giro con le nuove regole delle bozze e con la casella del progetto.
- Omi (concorrente): la capacità di memoria del modello consumer non è confermata da fonti ufficiali; controllare prima di scrivere confronti pubblici.
- Tindie × PCBWay: quali aggiunte sostanziali al banco XIAO si faranno prima del 31/1 per distinguerle dal lavoro già fatto.

## Produzione
- Produttore non deciso: nessun ordine confermato (solo preventivo e verifica a carrello dell'E73). Dipende dallo sponsor.
- I gusci SLA di JLC3DP possono viaggiare nello stesso pacco delle schede?
- Pannello unico notªpad + tag SwimTimer (file pronto in `kicad/pannello/`): confrontare il preventivo con le schede separate.
- Programmatore SWD: il Raspberry Pi 3 basta per il nRF52840? Altrimenti Raspberry Pi Debug Probe o Pico con `debugprobe`.

## App (banco di prova)
- Qualità e velocità della nuova trascrizione (turbo fp16 con finestre ai silenzi) su registrazioni vere: quanti minuti per ora di audio? La GPU integrata regge turbo o serve small?
- Soglia del suono del firmware 0.2.0 (minimo 120, fattore 3 sul fondo): perde parole dette piano? registra troppo rumore? Tarare con `INFO`/`VAD <n>`.
- Copia dei modelli su file (`app/modelli/`): provata solo la lettura; il pulsante «Salva i modelli in una cartella» va provato a mano.
- Comandi con la PWA fuori casa: come raggiungere i dispositivi da remoto in https (da decidere quando si passa al server MCP).
- Soglie delle voci (0,40 / 0,35) da tarare con conversazioni vere a 2–3 persone.
- Android: Capacitor (app vera, Bluetooth a schermo spento, installazione via USB) o PWA su https? iPhone: serve un Mac.
- Peso dei modelli sul telefono (base ~80 MB, small ~250 MB, voci 26 MB): scaricarli solo col Wi-Fi?
- Come portare trascrizione, voci e comandi nel server MCP (strumenti per l'AI scelta dall'utente).
- Repository dell'app: questo stesso o uno separato? Invitare l'amico come collaboratore.

## Basetta di ricarica (idea, dopo il primo ordine del monolite)
- Basetta con **XIAO RP2040** + molle pogo: alimenta il 5V per la carica e fa da **programmatore SWD** (firmware `debugprobe`, come un Pico), collegata al PC via USB-C.
- Il monolite invece non ci rientra: lo XIAO nRF52840 è troppo grande (21×17,8 mm) e ha troppo pochi GPIO.

## Standby e ascolto
- Firmware v0.1 (senza MK2 dal 7/12): soglia di livello su MK1 per lo standby, P0.03 in pull-down, campionamento a 10 s dell'accelerometro, rotazione degli indirizzi DULT.
- Con 2 microfoni sulla scheda: usarli per scegliere il canale migliore, ridurre il rumore e capire chi parla (sopra/davanti)?

## Design
- Effetto "monolite che si illumina tutto" (resina traslucida, più LED): eventualmente per una versione successiva.


## Revisione 24/11 (VM3011, LIS2DH12, cicalino)
- RISOLTO il 7/12: VM3011 fuori produzione (Digi-Key "obsoleto"), MK2 non montato nella v0.1. Per la v0.2: TDK T5848 (JLC C20344623, 220 pezzi, PDM con rilevamento del suono, solo 1,62–1,98 V) con una linea a 1,8 V e traslatori di livello, oppure tutto a 1,8 V col nPM1012.
- Canalino acustico per MK2: non serve nei gusci della v0.1 (MK2 non montato); il foro nella scheda resta e va coperto dalla resina senza conseguenze. Da riprendere nella v0.2.
- Cicalino 4×4 (KLJ-4020 / FST-4020): leggere volume e altezza sul datasheet; serve ≥ 60 phon a 25 cm col foro nel guscio. Posizione sul retro tra motorino e batteria (piazzole BZ+ / BZ−) e foro di uscita da decidere.
- Suite `verifica/`: aggiornare i test che controllano STAT, VBUS_SENSE, AO3400A e il vecchio MK2 prima del prossimo ordine.
- Find Hub: registrazione nella Nearby Console di Google (modulo di proposta) per un progetto non commerciale; Apple Find My solo con MFi.
- Disponibilità della BOM presso il produttore scelto: da verificare caricando la distinta (la scheda ora ha 10 Extended, prima 7).
- Se il produttore monta anche J1–J4: servono target di catalogo (es. Mill-Max 19xx, coda 0,76 mm) o spedire i nostri 2,0 × 4,0 mm; ricalcolare l'altezza dei contatti rispetto ai 4,4 mm dietro la scheda.

## Comunicazione
- Sottotitolo aggiornato il 25/11 («An open wearable voice recorder with an open data layer…»): README, pagina, `social/profili.md`, reel 2 e titolo della pagina PCBWay9 allineati. Da fare a mano: copiare le nuove bio sui profili Instagram, TikTok e YouTube. Restano «AI voice recorder» il post 1 già pubblicato e gli articoli già inviati a PCBWay (`docs/pcbway_*`, archivio).

## Architettura software (nuova, 25/11)
- Artefatti HTML/JS generati dall'AI e mostrati nell'app: come validarli o limitarli con regole verificabili (rischi: prompt injection da parlato altrui, login e cookie, WebKit su iPhone)?
- Server centrale: dove ospitarlo, costi, autenticazione (token personale in fase 1, OAuth 2.1 in fase 2), isolamento tra utenti; opzione self-hosted.
- Template agentico del server MCP: flusso, schema dei dati, uso del «sampling» solo dove il client lo supporta.
- Integrazioni: oggi il comando vocale chiama Home Assistant direttamente dall'app di prova; portarlo dietro il server MCP.

## Microfono MK1 (DGT006)
- Il MSM261DGT006 non ha codice LCSC né JLC (cercato il 25/11): BOM e `kicad/` restano sul DGT003 C48227730. Chiedere a MEMSensing se il DGT003 è a fine vita e se i campioni del DGT006 bastano per le prime schede (montaggio a mano).
- Mandare a MEMSensing la sezione 3D del percorso acustico (offrono una revisione gratuita)? Foro 0,8–1,0 mm e guarnizione in gomma: come realizzarli nella colata.

## Social
- Gli account social li gestiamo in due? (accesso condiviso: Centro gestione account Meta, canale YouTube come account brand)
- Pubblicazione Instagram automatica: oggi un'attività programmata via Chrome (dal 25/11 sceglie «Browser 1» perché con due Chrome collegati il post 1 si era fermato); più avanti Meta Business Suite (serve una pagina Facebook) o Buffer.

## Finanziamenti (25/11 sera)
- Pagina PCBWay9: pubblicarla subito (e aggiungere il video dopo) oppure aspettare le foto del banco? Verificare al primo accesso se la Community permette di modificarla dopo l'invio.
- Sondaggio per i futuri utenti (modulo breve, link nel post 3 e in bio): farlo?

## Decisione sul progetto (riunione della settimana prossima)
- Pausa fino a fine gennaio, pagare 2 schede (JLC o PCBWay) o abbandonare? Senza finanziamenti non si spende nulla.
