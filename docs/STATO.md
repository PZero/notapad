# Stato del progetto

**Ultimo aggiornamento:** 07/12/2026. **Fase 1:** scheda v0.1 progettata (ERC 0, DRC 0, parità 0, 130 via), copia in EasyEDA Pro pubblicata su OSHWLab, export **non congelati**. **Nessuna spesa senza finanziamenti.** Strada più probabile: EasyEDA Spark (iscrizione entro il 31/12).

## Fatto (sintesi)
- Concept, render, pagina (`pagina/`), scheda 4 strati 1,0 mm 16,5 × 38 mm generata da script; componenti e pin in `docs/pinout_v0.1.md`.
- Firmware di prova XIAO 0.2.0 e app 0.10.0: compilano, non collaudati con parlato vero. Firmware della scheda v0.1 non iniziato.
- **7/12, EasyEDA e OSHWLab:** EasyEDA Pro installato; progetto importato da KiCad, codici LCSC assegnati (E73 e VM3011 a mano), pezzi a mano fuori BOM, DRC 0. Gerber EasyEDA identici a KiCad (manca solo il disco di pasta attorno al foro di MK2). Pubblicato su OSHWLab (scheda «Full», CERN-OHL-S-2.0, senza costo stimato né video; accordo di licenza EasyEDA accettato dall'utente). Ultima modifica alla descrizione in revisione. Nickname «notapad» in revisione: per ora l'autore appare col nome reale.
- **7/12, MK2 non montato (DNP):** il VM3011 è fuori produzione (Digi-Key «obsoleto», JLC 0 pezzi). Tolto da BOM e CPL (`NON_MONTATI` in `notapad_def.py`), da EasyEDA e dalla descrizione OSHWLab; rame e Gerber identici (controllati file per file), suite `verifica/` ripassata senza problemi nuovi. Risveglio acustico hardware alla v0.2.
- **7/12, disponibilità JLC:** tutti i pezzi montati a magazzino (E73 547, NAND 176, LIS2DH12 898, LED RGB solo 38). E73 e LIS2DH12 richiedono il montaggio Standard. 9 Extended.
- **7/12, regolamento Spark letto:** 5 PCB + 2 montate, ~80% coperto, solo pezzi a magazzino, coupon da usare entro 7 giorni; premi 500–30.000 $ (28 vincitori), finalisti a gennaio, vincitori ad aprile; se finalisti, scheda funzionante da spedire a Hong Kong. Il costo stimato non conta; il video YouTube pesa solo nel 20% di popolarità.
- **7/12, posta:** bozze in Gmail per Aivon, Ebyte e Nordic (ringraziamento per DK e PPK II, arrivati); disegno di montaggio PDF per Aivon (`kicad/fab_out/aivon/`). Ringraziamento a Nordic in README e pagina.
- Sponsor: Ebyte sì ma a rimborso (accordo non letto); Aivon solo preventivo; PCBWay 50 $ con esclusiva (rifiutato); Nordic kit arrivati, nPM1012 a gennaio. GitHub Sponsors attivo; Tindie iscritti.
- Social: post 1–3 usciti; 4–7 programmati fino al 9/12 (esiti dal 3/12 non controllati).

## In corso
- Revisioni OSHWLab (descrizione e nickname).
- Bozze in Gmail da rileggere e inviare dall'utente (Nordic; Aivon forse già inviata).
- Attesa risposte: MEMSensing (DGT006), Macnica/Winbond, Aivon (preventivo).

## Prossimi passi
1. **Riunione con l'amico:** Spark sì o no; chi è il partecipante.
2. Se Spark: iscrizione entro il 31/12 (dati personali e regole: solo con OK esplicito), poi richiesta del materiale (ordine JLC Standard, MK1 +180° nell'anteprima, controllo antenna dell'E73).
3. Chiedere al responsabile Spark se vale la CERN-OHL-S, visto che la pagina OSHWLab dice «any commercial use is prohibited».
4. Leggere l'accordo Ebyte e decidere.
5. Prove con i kit Nordic: consumi col PPK II (anche standby senza MK2), nRF54L15, nPM1012 per la v0.2 (linea 1,8 V per il T5848).
6. Video demo con riprese vere per i concorsi PCBWay (24 e 31/1) e, se serve, per Spark.
7. GitHub Sponsors in FUNDING.yml e README; riaccendere il controllo automatico della posta.

## In pausa
- Ordini e pre-order (finché non arrivano finanziamenti). Firmware Zephyr della scheda. App nativa. Find Hub / Find My.

## Abbandonato
- Variante con XIAO; NLnet (policy AI); concorso Autodesk; VM3011 nella v0.1.

## Costi
- Con Spark: ~20% di schede e montaggio + tasse (qualche decina di euro). Senza: preventivo JLC Standard da rifare (~97 € del 21/11 + ~70 $ di spese fisse). Kit Nordic, EasyEDA, social: 0 €.
