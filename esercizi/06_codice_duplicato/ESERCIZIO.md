# Esercizio 6 — Il codice duplicato: `ai_decision`

## Obiettivo
Trovare una definizione duplicata di funzione, capire quale viene usata da Python e decidere cosa fare, lavorando su una copia.

## Il problema
In `smart_chaos.py` la funzione `ai_decision` è definita **due volte**:
- riga ~3201 (prima versione)
- riga ~3449 (seconda versione, quella attiva)

Python esegue la definizione che arriva per ultima.

## Compito
Lavora SOLO su una copia (`smart_chaos_copia.py`), mai sul file originale.

1. Copia `smart_chaos.py` in questa cartella come `smart_chaos_copia.py`.
2. Spiega in `risposte.txt` quale delle due versioni viene usata, e perché.
3. Confronta le due versioni: quali differenze trovi? Quale ha il prompt più completo?
4. Prova a rimuovere la prima versione nella copia. Il programma continua a funzionare allo stesso modo? Spiega perché.
5. Scrivi in `risposte.txt` una frase su quando sarebbe utile avere due funzioni con lo stesso nome e quando invece è un errore.

## Lista di controllo
- [ ] Il file originale non è stato modificato
- [ ] Hai verificato la copia con `python -m py_compile smart_chaos_copia.py`
- [ ] Hai spiegato la regola "vince l'ultima definizione"
