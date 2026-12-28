# Esercizio 2 — Trova le funzioni

## Obiettivo
Imparare a orientarti in un file lungo, usando la mappa della guida (§3) e la ricerca di testo.

## Compito
Senza leggere tutto il file, rispondi per iscritto (in un file `risposte.txt` in questa cartella):

1. In quale riga è definita la funzione `terminal_log`?
2. Qual è la funzione che costruisce il prompt per Ollama? Che nome ha e in quale riga inizia?
3. Quante volte è definita la funzione `ai_decision`? In quali righe?
4. In quale sezione si trova `wait_for_cpu`?
5. Quale funzione contiene la scritta `"Ollama Server: ATTIVO"`?
6. Quante funzioni `_jda_` ci sono (cerca il prefisso)?

## Come lavorare
Usa la ricerca (`Ctrl+F` nell'editor) oppure, dal terminale:
```powershell
Select-String -Path smart_chaos.py -Pattern "def terminal_log"
```

## Lista di controllo
- [ ] Hai verificato ogni risposta con la ricerca, non a memoria
- [ ] Per la domanda 3 hai notato quale versione viene usata davvero (spiega perché nel file `risposte.txt`)
