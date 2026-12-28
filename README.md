# ChaosGPT 2.0: implementazione di agenti di intelligenza artificiale autonoma

![Licenza: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![Modello: qwen2.5-7b](https://img.shields.io/badge/Model-qwen2.5--7b-blue)
![Motore: Ollama](https://img.shields.io/badge/Engine-Ollama-orange)
![Visione: supportata](https://img.shields.io/badge/Vision-Enabled-green)

## 🤖 Panoramica del progetto
Questo repository presenta un'implementazione autonoma di **ChaosGPT 5.4**, ottimizzato per l'esecuzione locale utilizzando il **Lama 3.2:1b** modello tramite **Ollama**. Una differenza delle interfacce di chat standard, ChaosGPT 2.0 opera all'interno di un ciclo continuo di "Pensiero-Azione-Osservazione", che gli consensi di ragiungere obiettivi complessi senza ricerca un costante intervento umano.

Ora aggiornato con **Capacità di visione artificiale**, l'agente può percepire il suo ambiente e interagire direttamente con l'interfaccia desktop.

> [!IMPORTANTE]
> **Disclaimer:** Questo progetto è destinato in modo esclusivo a scopi educativi e di ricerca rigorosa l'autonomia dell'intelligenza artificiale. Utilizzare la responsabilità.

---

## 🚀 Caratteristiche principali della versione 5.4

### 👁️ Visione e controllo desktop
ChaosGPT 2.0 ora è presente **Messa a terra visiva**. L'agente può:
* **Schermi di Analisi gli:** "Visualizza" lo stato attuale del tuo desktop o di applicazioni specifiche.
* **Controllo del mouse:** Identifica gli elementi dell'interfaccia utente (pulsanti, icone, campi di testo) e calcola le coordinate per eseguire clic, trasformazioni e movimenti.
* **Feedback in tempo reale:** Utilizza la conferma visiva per verificare se un'azione (come fare clic su un pulsante "Invia") ha avuto successo.

### 🧠 Ragimento anticipato (Albero dei pensieri)
ChaosGPT 2.0 va oltre la semplice previsione delle parole: esplorazione molto multipla percorsi di formazione, valutando la probabilità di successo di ogni passaggio prima dell'esecuzione.

### 💾 Memoria a lungo termine (integrazione RAG)
Integrato con un **Banca dati veterinari**, l'agente può:
* Memorizza e indica le informazioni fornite dalle ricerche sul web.
* Ricorda gli errori precedenti per evitare ripetizioni.
* Mantenere il concorso nelle sessioni che durano più giorni.

### 🛠️ Accesso agli strumenti nativi
L'agente è stato di una suite di strumenti locali:
* **Browser Web:** Per la cotta di informazioni in tempo reale.
* **Terminale/Shell:** Per eseguire script Python in un ambiente sicuro e sandbox.
* **File Gestore:** Per leggi e scrivere documentazione e registri locali.

---

## 🛠️ Tecnico dello stack
* **LLM:** `huihui_ai/dolphin3-abliterated:8b` (predefinito, tramite Ollama). Vedi la sezione *Modelli*.
* **Motore di visione:** Modulo integrato di analisi degli screenshot.
* **Tempo di esecuzione:** [Ollama](https://ollama.ai/)
* **Architettura:** Flusso di lavoro agente (autocorrezione e liberazione)
* **Memoria:** Incorporazioni vettoriali per l'architettura persistente.

---

## 📋 Vieni divertente locale

Guida per Windows 10 e 11. Esegui un comando alla volta.

1. **Installa i programmi:**
   * [Python 3.10 o successivo](https://www.python.org/downloads/): durante l'installazione spunta *Add Python to PATH*.
   * [Git](https://git-scm.com/download/win).
   * [Ollama](https://ollama.com).
   * [Tesseract OCR](https://github.com/UB-Mannheim/tesseract/wiki), consigliato per leggere lo schermo.

2. **Scarica il progetto** (ramo `chaos_core`):
   ```powershell
   git clone -b chaos_core https://github.com/blue-terminal/ChaosGPT.git
   ```
   ```powershell
   cd ChaosGPT
   ```

3. **Installa le dipendenze:**
   ```powershell
   pip install ultralytics opencv-python pyautogui requests pillow pytesseract gTTS pygame paramiko colorama numpy psutil pyperclip SpeechRecognition PyAudio
   ```
   Solo se vuoi leggere PDF, Word ed Excel:
   ```powershell
   pip install pypdf pdfplumber python-docx openpyxl
   ```

4. **Scarica il modello:**
   ```powershell
   ollama pull huihui_ai/dolphin3-abliterated:8b
   ```

5. **Avvia:** doppio clic su `AVVIA_CHAOS_GPT.bat`, oppure:
   ```powershell
   python chaos_gpt.py
   ```

> [!WARNING]
> Il programma muove mouse e tastiera, esegue comandi PowerShell e può spegnere il PC se l'obiettivo contiene "spegni" o "riavvia". Per fermarlo chiudi la finestra del terminale: `Ctrl+C` viene ignorato.
>
> **Esegue codice senza chiedere conferma.** Il modello può scrivere script Python ed eseguirli subito, con i tuoi stessi permessi: uno script sbagliato può cancellare o modificare file. Anche il testo di una pagina web letta con `web_request` potrebbe spingerlo a farlo. Usalo su un PC di prova o in una macchina virtuale, senza dati importanti.

Configurazione e problemi comuni: [INSTALLAZIONE.md](INSTALLAZIONE.md).

---

## 🎮 Versione 5.4: gaming (Warpips)

`gaming_warpips.py` schiera le truppe in Warpips da solo e impara dalle vittorie e dalle sconfitte che gli segni. Si avvia con `AVVIA_GIOCO_WARPIPS.bat`.

Istruzioni: [MANUALE_GAMING.md](MANUALE_GAMING.md).

---

## 🧩 Modelli

| Modello | Download | Note |
|---|---|---|
| `huihui_ai/dolphin3-abliterated:8b` | circa 5 GB | predefinito; versione senza le protezioni del modello originale (*abliterated*) |
| `qwen2.5:7b` | circa 4,7 GB | alternativa con le protezioni, risposte in JSON più affidabili |

Per usare `qwen2.5:7b` scaricalo con `ollama pull qwen2.5:7b` e cambia la riga `OLLAMA_MODEL` in `smart_chaos.py`.

> [!ATTENZIONE]
> Un modello *abliterated* non rifiuta le richieste rischiose. Questo agente controlla mouse, tastiera, applicazioni e PowerShell: usalo solo su un PC tuo, e limita i comandi possibili (vedi `parse_voice_command` in `smart_chaos.py`).
