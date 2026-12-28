# Esercizio 3 — Capire i parametri: la soglia CPU

## Obiettivo
Capire cosa fanno i parametri di una funzione e come cambiano il comportamento, senza modificare il codice logico.

## Il codice
La funzione è `wait_for_cpu(high_threshold=90, cool_threshold=70)` (riga ~728).

Riassunto:
- Se la CPU è **>= high_threshold** (90%), il programma si ferma, libera memoria e aspetta.
- Continua quando la CPU scende a **<= cool_threshold** (70%).

## Compito
1. Scrivi in `risposte.txt` cosa succede se imposti `high_threshold=50` e `cool_threshold=40`.
2. Spiega perché `cool_threshold` deve essere più basso di `high_threshold`. Cosa succederebbe se fossero uguali?
3. Scrivi come cambieresti la chiamata nella funzione per usare soglie 80 e 60, senza cambiare il valore di default nella definizione.
4. Trova dove viene chiamata `wait_for_cpu` nel file e dimmi se viene chiamata con parametri personalizzati.

## Lista di controllo
- [ ] Hai scritto la risposta a ogni punto in `risposte.txt`
- [ ] Hai spiegato la differenza tra "definizione" e "chiamata" di una funzione
