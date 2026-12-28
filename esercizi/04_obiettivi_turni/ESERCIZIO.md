# Esercizio 4 — Il ciclo dei turni e gli obiettivi

## Obiettivo
Capire come `run_smart_chaos` sceglie l'obiettivo ad ogni turno, leggendo `obiettivi.txt`.

## Il codice
Dentro `run_smart_chaos` (riga ~4535), nel ciclo `while True`:
- Il contatore `turn` aumenta a ogni giro.
- L'obiettivo viene letto da `obiettivi.txt`, una riga per volta: `lines[turn % len(lines)]`.
- Le righe vuote e quelle che iniziano con `#` vengono ignorate.

## Compito
1. Crea (o modifica una copia di) un file `obiettivi_prova.txt` con 3 righe:
   ```
   # questo è un commento
   esplora le cartelle
   cerca un'immagine

   controlla il sistema
   ```
2. Su un foglio, scrivi quale obiettivo verrebbe scelto ai turni 1, 2, 3 e 4. Ricorda che le righe vuote e i commenti non contano.
3. Spiega cosa fa l'operatore `%` in `turn % len(lines)`. Cosa succede quando `turn` supera la lunghezza della lista?
4. Trova il punto in cui il programma usa invece la finestra OBJ> (`_cv_user_objective`). Quale ha la priorità?

## Lista di controllo
- [ ] Hai calcolato a mano i 4 turni, senza eseguire il programma
- [ ] Hai spiegato la priorità tra OBJ> e `obiettivi.txt`
