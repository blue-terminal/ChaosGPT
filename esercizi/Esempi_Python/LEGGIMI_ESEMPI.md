# Esempi Python per ogni funzione di smart_chaos.py

## Come usarli

1. Apri un terminale nella cartella `Esempi_Python`.
2. Lancia un file alla volta:
   ```powershell
   python 01_sensori_memoria_e_utilita.py
   ```
3. Ogni riga stampa `nome_funzione -> risultato`.

## Azioni fisiche

Gli esempi che muovono mouse, scrivono, suonano, usano la webcam o aprono finestre
sono **disattivati** per default. Per eseguirli:

1. Apri `_comune.py`.
2. Cambia `AZIONI_FISICHE = False` in `AZIONI_FISICHE = True`.
3. Salva il lavoro aperto: alcuni esempi cliccano o scrivono sullo schermo.

## Cosa contiene ogni file

| File | Funzioni coperte |
|---|---|
| `01_sensori_memoria_e_utilita.py` | log, CPU, Ollama, memoria, registro dei tool |
| `02_mouse.py` | movimenti e click del mouse |
| `03_tastiera_finestre_e_appunti.py` | tasti, scorciatoie, appunti, finestre |
| `04_browser_ricerca_e_sistema.py` | browser, ricerca, sistema, microfono |
| `05_visione.py` | screenshot, OCR, colori, webcam |
| `06_file_ai_e_pianificatore.py` | file, intelligenza artificiale, parsing, pianificatore |
| `07_funzioni_non_eseguite.py` | solo spiegazioni: spegnimento, codice generato, rete offensiva |

## Perché alcune funzioni non sono eseguite

Il file `07_funzioni_non_eseguite.py` le spiega ma non le chiama. Spengono il PC,
eseguono codice non verificato o toccano la sicurezza di rete. Non le avviamo
nemmeno negli esempi.

## Prerequisiti

- Le librerie del progetto installate (vedi la guida, §2).
- Il progetto in `C:\Users\NOME_UTENTE\Downloads\ChaosGPT-main\ChaosGPT-main`.
  Se si trova altrove, cambia `PROGETTO` in `_comune.py`.
- Ollama acceso per gli esempi che chiamano l'IA.
