# ChaosGPT / smart_chaos.py — Installazione e configurazione

Guida per installare e configurare `smart_chaos.py` su Windows.

> **Attenzione:** il programma controlla mouse, tastiera, applicazioni e PowerShell. Avvialo solo su un PC tuo e tienilo d'occhio mentre lavora.

## 1. Requisiti

- Windows 10 o 11
- Python 3.10 o successivo (con l'opzione "Add Python to PATH")
- [Ollama](https://ollama.com) per il modello linguistico locale
- [Tesseract OCR](https://github.com/UB-Mannheim/tesseract/wiki) per la lettura del testo (opzionale, ma consigliato)
- Una webcam e un microfono, se vuoi usare la visione e i comandi vocali (opzionali)

## 2. Librerie Python

Apri il terminale nella cartella del progetto ed esegui:

```powershell
pip install ultralytics opencv-python pyautogui requests pillow pytesseract gTTS pygame paramiko colorama numpy psutil pyperclip SpeechRecognition PyAudio
```

`tkinter` di solito è già incluso con Python. Se manca, reinstalla Python selezionando "tcl/tk".

## 3. Ollama e modello

1. Installa Ollama e avvialo (di solito si avvia da solo; altrimenti esegui `ollama serve`).
2. Scarica il modello predefinito:

```powershell
ollama pull huihui_ai/dolphin3-abliterated:8b
```

3. Verifica che il server risponda su `http://localhost:11434`. Puoi controllare i modelli installati con `ollama list`.

## 4. Tesseract (OCR)

Installa Tesseract nel percorso predefinito `C:\Program Files\Tesseract-OCR\`. Se lo installi altrove, cambia il percorso nel file `smart_chaos.py` dove viene cercato `tesseract.exe`.

## 5. Configurazione nel file `smart_chaos.py`

Le impostazioni principali si trovano vicino all'inizio del file:

| Cosa | Dove | Esempio |
|---|---|---|
| Modello Ollama | riga `OLLAMA_MODEL` (circa riga 544) | `"huihui_ai/dolphin3-abliterated:8b"` |
| Indirizzo Ollama | riga `OLLAMA_URL` (circa riga 543) | `http://localhost:11434/api/generate` |
| Percorso di Ollama | funzione che avvia Ollama (circa riga 4640) | `%LOCALAPPDATA%\Programs\Ollama\ollama.exe` |
| Percorso del browser | lista di `vivaldi.exe` (circa riga 970) | `C:\Users\NOME_UTENTE\AppData\Local\Vivaldi\Application\vivaldi.exe` |
| Soglie CPU | funzione `wait_for_cpu` | pausa sopra il 90% di CPU |

Sostituisci **`NOME_UTENTE`** con il nome della tua cartella utente di Windows. Puoi vederlo digitando `echo %USERNAME%` nel prompt dei comandi.

Per cambiare modello, sostituisci la riga `OLLAMA_MODEL`. Se vuoi un modello alternativo già predisposto nel file, togli il commento alla riga corrispondente.

## 6. Avvio

```powershell
python smart_chaos.py
```

All'avvio il programma:
1. controlla che Ollama risponda, altrimenti lo avvia;
2. apre la finestra "ChaosGPT Input" per scrivere l'obiettivo (formato `OBJ>`);
3. se la webcam è disponibile, esegue una prima analisi e saluta a voce;
4. avvia l'ascolto dei comandi vocali.

Per fermarlo, chiudi il terminale: `Ctrl+C` viene ignorato.

## 7. Problemi comuni

| Sintomo | Cosa fare |
|---|---|
| `Ollama non disponibile` | Avvia `ollama serve` a mano e controlla `http://localhost:11434` nel browser. |
| La webcam non si apre | Controlla in Gestione dispositivi che la camera sia attiva, e che nessun'altra app la stia usando. Verifica il permesso "Fotocamera" in Impostazioni → Privacy. |
| Nessun suono dalla voce | La sintesi vocale usa gTTS e quindi richiede connessione internet. |
| Il microfono non funziona | Controlla il permesso "Microfono" in Impostazioni → Privacy e che sia il dispositivo predefinito. |
| Errori `JSONDecodeError` nel log | Il modello non ha restituito JSON valido: prova un modello più capace, o riavvia Ollama. |
| `ModuleNotFoundError` | Installa la libreria mancante con `pip install nome_libreria`. |
