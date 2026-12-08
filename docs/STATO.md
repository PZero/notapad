# Stato del progetto

**Ultimo aggiornamento:** 08/12/2026. **Fase 1:** scheda v0.1 progettata (ERC 0, DRC 0, parità 0, 130 via), copia in EasyEDA Pro pubblicata su OSHWLab (in revisione), export **non congelati**. **Iscritti a EasyEDA Spark 2026** (7/12). **Nessuna spesa senza finanziamenti.**

## Fatto (sintesi)
- Concept, render, pagina (`pagina/`), scheda 4 strati 1,0 mm 16,5 × 38 mm generata da script; componenti e pin in `docs/pinout_v0.1.md`.
- Firmware di prova XIAO 0.2.0 e app 0.10.0: compilano, non collaudati con parlato vero. Firmware della scheda v0.1 non iniziato.
- **7/12, EasyEDA e OSHWLab:** progetto importato in EasyEDA Pro, codici LCSC assegnati, DRC 0, Gerber identici a KiCad (manca solo il disco di pasta attorno al foro di MK2). Pubblicato su OSHWLab («Full», CERN-OHL-S-2.0); descrizione e nickname «notapad» in revisione, per ora l'autore appare col nome reale (accettato).
- **7/12, MK2 non montato (DNP):** VM3011 fuori produzione; tolto da BOM e CPL (`NON_MONTATI` in `notapad_def.py`), rame e Gerber identici, suite `verifica/` ripassata. Risveglio acustico hardware alla v0.2.
- **7/12, disponibilità JLC:** tutti i pezzi montati a magazzino (E73 547, LIS2DH12 898, LED RGB solo 38). E73 e LIS2DH12 richiedono il montaggio Standard. 9 Extended.
- **7/12, EasyEDA Spark:** regolamento letto (5 PCB + 2 montate, ~80% coperto, solo pezzi a magazzino, coupon da usare entro 7 giorni; finalisti a gennaio, vincitori ad aprile; se finalisti, scheda funzionante a Hong Kong). **Iscrizione inviata** (partecipa l'utente). Licenza: la CERN-OHL-S-2.0 è tra quelle ammesse dall'accordo OSHWLab, non va cambiata; la frase «any commercial use is prohibited» è testo della piattaforma.
- **7/12, coupon bloccati:** il passo 3 (Apply Coupon) si sblocca dopo il passo 2 (Create Project); «Submit existing project» mostra solo progetti pubblicati e notapad_v0.1 è ancora «Pending». Nessun invio, nessuna spesa.
- **7/12, video per Spark:** traccia in `docs/finanziamenti/video_spark_traccia.md` (privata): due versioni (YouTube 75–90 s, Short 25–30 s). Provato il render 3D della scheda con `kicad-cli pcb render` (circa 14 s a fotogramma); registrazioni dello schermo e montaggio con ffmpeg a carico di Claude. Il monolite fisico non esiste: nella fase 1 solo render. Il video si carica dopo, a schede arrivate.
- **7/12, posta:** bozze in Gmail per Aivon, Ebyte e Nordic; disegno di montaggio PDF per Aivon. Ringraziamento a Nordic in README e pagina; **logo Nordic non autorizzato**: resta commentato (README e pagina) fino all'OK scritto.
- Sponsor: Ebyte sì ma a rimborso (accordo non letto); Aivon solo preventivo; PCBWay 50 $ con esclusiva (rifiutato); Nordic kit arrivati, nPM1012 a gennaio. GitHub Sponsors attivo; Tindie iscritti.
- Social: post 1–3 usciti; 4–7 programmati fino al 9/12 (esiti dal 3/12 non controllati).

## In corso
- Revisione OSHWLab di notapad_v0.1 (descrizione, nickname): da questa dipende il passo 2 di Spark.
- Bozze in Gmail da rileggere e inviare dall'utente (Nordic; Aivon forse già inviata). Mail di conferma Spark non ancora arrivata.
- Attesa risposte: MEMSensing (DGT006), Macnica/Winbond, Aivon (preventivo).

## Prossimi passi
1. Appena il progetto è pubblicato: Spark passo 2 («Submit existing project»), poi passo 3 (coupon). Se la revisione tarda, scrivere al referente Spark (bozza): come collegare un progetto in revisione, e cosa vale il 31/12 (iscrizione o progetto finito).
2. Richiesta coupon: carrello JLC con montaggio Standard, MK1 +180° nell'anteprima, controllo antenna dell'E73. Il pagamento del 20% lo fa l'utente.
3. Video: render 3D e registrazioni dello schermo (Claude); riprese del banco XIAO con la voce (utente). Servono anche a PCBWay (24 e 31/1).
4. Leggere l'accordo Ebyte e decidere.
5. Prove con i kit Nordic: consumi col PPK II, nRF54L15, nPM1012 per la v0.2 (linea 1,8 V per il T5848).
6. GitHub Sponsors in FUNDING.yml e README; riaccendere il controllo automatico della posta.

## In pausa
- Ordini e pre-order (finché non arrivano i coupon o finanziamenti). Firmware Zephyr della scheda. App nativa. Find Hub / Find My.

## Abbandonato
- Variante con XIAO; NLnet (policy AI); concorso Autodesk; VM3011 nella v0.1.

## Costi
- Con Spark: ~20% di schede e montaggio + tasse (qualche decina di euro). Senza: preventivo JLC Standard da rifare (~97 € del 21/11 + ~70 $ di spese fisse). Kit Nordic, EasyEDA, social: 0 €.
