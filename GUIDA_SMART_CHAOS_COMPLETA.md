# Guida completa a `smart_chaos.py` (da zero)

Questa guida spiega cosa fa `smart_chaos.py`, come è organizzato, come segue un'azione dall'inizio alla fine, cosa fa ogni gruppo di funzioni (con esempi) e come aggiungere nuove funzionalità senza rompere tutto.

Le righe citate (es. *riga 4193*) si riferiscono al file così com'è nel repository al momento di questa guida. Se modifichi il file, i numeri cambiano: usa la ricerca (`Ctrl+F`) con il nome della funzione.

---

## 1. Cos'è, in una pagina

`smart_chaos.py` è un **agente autonomo** che gira su Windows e:

1. **Vede** lo schermo (screenshot, OCR, OpenCV, opzionalmente webcam e YOLO).
2. **Pensa** chiedendo a un modello linguistico locale (Ollama, modello `qwen2.5`) cosa fare. La risposta deve essere in **JSON**, con una lista di azioni.
3. **Agisce** muovendo il mouse, premendo tasti, aprendo programmi, scrivendo testo, eseguendo comandi PowerShell, ecc.
4. **Ricorda** salvando eventi in un database SQLite (`agent_memory.db`).
5. Mostra tutto in una **finestra grafica** (HUD/Hub) e in una piccola finestra "OBJ>" dove puoi scrivere un obiettivo.

Il ciclo è sempre lo stesso: **percepisci → ragiona → agisci → ricorda → ripeti**.

Il file è unico (circa 4.900 righe) di proposito: tutto è in un solo posto, quindi ogni parte si trova con la ricerca.

---

## 2. Cosa serve per farlo girare

- **Python 3** su Windows.
- **Ollama** installato e in esecuzione (il programma prova ad avviarlo da solo, cercando `ollama.exe`).
- Librerie (la riga 16 del file le elenca):

```powershell
pip install ultralytics opencv-python pyautogui requests pillow pytesseract gTTS pygame paramiko colorama
```

Servono anche `numpy`, `psutil`, `pyperclip`, `SpeechRecognition` (per il microfono) e `tkinter` (di solito già incluso con Python).

- Per l'OCR: **Tesseract** installato (il codice cerca `tesseract.exe` in `C:\Program Files\Tesseract-OCR\`). Se non c'è, il programma usa un'analisi dei pixel più povera.

**Avvio:** il punto d'ingresso è in fondo al file (riga 4877):

```python
if __name__ == "__main__":
    run_smart_chaos()
```

Si avvia con `python smart_chaos.py` oppure con i file `.bat` della cartella (`AVVIA_SMART_CHAOS.bat`).

---

## 3. Mappa del file

Il file ha un indice in testa (righe 1-15). Ecco la mappa ragionata, con le sezioni reali:

| Righe | Sezione | Cosa contiene |
|---|---|---|
| 22-79 | **Import** | Tutte le librerie usate |
| 81-94 | `pyperclip_type` | Scrive testo non ASCII passando dagli appunti |
| 96-142 | `ocr_fallback` | OCR con Tesseract o, se manca, analisi pixel |
| 144-187 | Comandi vocali | Thread che ascolta il microfono e riempie una coda |
| 196-218 | `fart_effect` | Effetto audio/testo casuale (dettaglio ludico) |
| 220-455 | **Modalità "JDA"** | Ciclo di apprendimento per giochi: osserva lo schermo, muove tasti/mouse, salva log |
| 473-533 | Log dei tool | Tabella `tool_logs` nel database |
| 541-560 | **Config** | `OLLAMA_URL`, `OLLAMA_MODEL`, `get_active_model()` |
| 562-588 | Stato globale | Variabili condivise: `current_mission`, `log_history`, `mouse_lock`, ecc. |
| 596-657 | **`AgentMemory`** | Memoria SQLite: `store`, `retrieve_recent`, `retrieve_semantic`, `backup` |
| 664-717 | **`ToolRegistry`** | Registro dei "poteri" (tool) con descrizione e parametri |
| 720-779 | Sensori | `wait_for_cpu`, `prune_old_screenshots`, `terminal_log` |
| 782-1420 | **Azioni fisiche** | Mouse, tastiera, Vivaldi, ricerca, scansione disco, sistema |
| 1421-1642 | **Scrittura avanzata** | Tasti, appunti, finestre, `open_app`, screenshot |
| 1644-2056 | **Computer vision** | OpenCV, OCR di regioni, click intelligenti, webcam |
| 2059-2175 | `percepisci_e_rispondi` | Legge lo schermo, chiede all'IA una risposta, la digita |
| 2180-2405 | **File** | `apri_file`, `leggi_file`, `cerca_file`, `impara_da_file` |
| 2410-2476 | **Sistema** | Spegni, riavvia, sospendi, blocca, annulla spegnimento |
| 2477-2536 | `scrivi_ed_esegui_codice` | Salva ed esegue codice Python generato dall'IA |
| 2538-2592 | `capture_screen`, `speak` | Screenshot per l'IA e voce (gTTS + pygame) |
| 2593-3095 | **HUD e effetti** | Overlay, finestra obiettivi, thread decorativi |
| 3101-3142 | `TaskPlanner` | Pianificatore: obiettivo → piano → verifica |
| 3144-3200 | `brute_force_attack`, `scan_ports` | Tool di rete (vedi nota sicurezza, §10) |
| 3201-3228 | `ai_decision` (**prima versione**) | Vedi nota: viene sovrascritta |
| 3230-3448 | Parsing della risposta | `extract_and_parse_json`, parser di testo libero |
| 3449-3892 | **`ai_decision` (versione attiva)** | Il "cervello": prompt, obiettivi, chiamata a Ollama |
| 3893-3962 | **`ChaosUI`** | La finestra grafica principale (Hub rossa) |
| 3963-4079 | Tool extra | `webcam_vision_learn`, `auto_exploit`, `activate_network_shields`, ecc. |
| 4081-4533 | **`singolo_operaio`** | Il "braccio": prende un'azione e la esegue (catena `if/elif`) |
| 4535-4876 | **`run_smart_chaos`** | Il "cuore": avvia tutto e contiene il ciclo infinito |
| 4877-4878 | Entry point | `if __name__ == "__main__"` |
| 4880-4923 | Manuale nel file | Commenti con le indicazioni originali dell'autore |

> **Nota:** il manuale in fondo (righe 4880-4923) cita `get_system_context()`, ma questa funzione **non esiste nel file**. Il riferimento corretto per i sensori è `wait_for_cpu()` (riga 728).

---

## 4. Come si muove un'azione (il percorso completo)

Questo è il flusso reale, dal primo pensiero all'azione fisica:

```
run_smart_chaos()                       [riga 4535]  ciclo infinito "while True"
  │
  ├─ legge l'obiettivo:
  │     1. finestra OBJ> (_cv_user_objective)
  │     2. file obiettivi.txt (una riga per turno, righe con # ignorate)
  │     3. missioni autonome di riserva
  │
  ├─ raccoglie la percezione (schermo, OCR, CV, memoria recente)
  │
  ├─ ai_decision(context, history)        [riga 3449]
  │     costruisce un prompt e chiama Ollama (OLLAMA_URL)
  │     la risposta è JSON del tipo:
  │     {"thoughts": "...", "mission": "...", "speak": "...",
  │      "actions": [{"cmd": "move", "x": 500, "y": 400}, {"cmd": "click"}]}
  │
  ├─ per ogni azione:
  │     singolo_operaio(act)              [riga 4081]
  │         ripulisce il nome del comando ("click()" -> "click")
  │         stampa l'annuncio vocale/log
  │         catena if/elif su 'cmd' -> chiama la funzione giusta
  │
  └─ salva il ragionamento in ragionamento.log e ricomincia
```

**La regola da ricordare:** l'IA non esegue nulla direttamente. Produce **dati** (JSON). Il programma legge quei dati e decide cosa fare con `singolo_operaio`. Per questo puoi cambiare il comportamento senza toccare la parte fisica.

---

## 5. Le funzioni, per gruppo, con esempi

Ogni funzione restituisce una **stringa di esito** (es. `"Click eseguito a 500,400"`) oppure un messaggio d'errore. Questo è importante, perché il `TaskPlanner` cerca le parole `ERRORE` o `FALLITO` per capire se un'azione è andata male (riga 3127).

### 5.1 Mouse

| Funzione | Riga | Cosa fa | Esempio di JSON che la chiama |
|---|---|---|---|
| `move_mouse(x, y, duration)` | 782 | Sposta il mouse in modo assoluto | `{"cmd": "move", "x": 500, "y": 400}` |
| `move_relative(dx, dy)` | 796 | Sposta rispetto alla posizione attuale | `{"cmd": "move_relative", "dx": 50, "dy": 0}` |
| `click_mouse(x, y)` | 805 | Click sinistro | `{"cmd": "click"}` |
| `double_click` / `triple_click` | 821 / 869 | Doppio o triplo click | `{"cmd": "double_click", "x": 100, "y": 200}` |
| `right_click_mouse` | 837 | Click destro (menu contestuale) | `{"cmd": "right_click"}` |
| `middle_click` | 853 | Click con la rotella | `{"cmd": "middle_click"}` |
| `drag_mouse(x, y)` | 885 | Trascina tenendo premuto | `{"cmd": "drag", "x": 300, "y": 300}` |
| `scroll_mouse(amount)` | 1258 | Scorre (positivo su, negativo giù) | `{"cmd": "scroll", "amount": -300}` |

**Esempio di codice:** il click con coordinate facoltative usa il `mouse_lock` per non far litigare due thread:

```python
def click_mouse(x=None, y=None):
    global chaos_x, chaos_y
    with mouse_lock:                      # un solo thread alla volta
        if x is not None and y is not None:
            move_mouse(x, y, duration=0.1)
        else:
            pyautogui.moveTo(chaos_x, chaos_y, duration=0.1)
        pyautogui.click()
```

Il `mouse_lock` (riga 578) è un `RLock`: impedisce che due azioni in parallelo muovano il mouse insieme.

### 5.2 Tastiera e testo

| Funzione | Riga | Cosa fa |
|---|---|---|
| `type_text(text)` | 899 | Scrive testo incollandolo dagli appunti (gestisce accenti e simboli) |
| `keyboard_write(text)` | 1426 | Scrive lettera per lettera con ritardi casuali, "a velocità umana" |
| `press_key(key)` | 927 | Preme un tasto (`enter`, `esc`, `tab`, `space`...) |
| `hotkey(*keys)` | 937 | Combinazione (`ctrl`+`c`, `win`+`r`) |
| `type_and_confirm(text)` | 1575 | Scrive e preme Invio (barre di ricerca) |
| `select_all`, `copy_text_clipboard`, `paste_from_clipboard`, `cut_text_clipboard` | 1448-1484 | Ctrl+A, Ctrl+C, Ctrl+V, Ctrl+X |
| `clipboard_set` / `clipboard_get` | 1582 / 1590 | Legge e scrive gli appunti |

**Esempio:**

```python
def press_key(key):
    with mouse_lock:
        k = key.lower().strip()
        pyautogui.press(k)
        return f"Tasto premuto: {k}"
```

Chiamata dall'IA: `{"cmd": "press", "key": "enter"}`.

### 5.3 Finestre e programmi

| Funzione | Riga | Cosa fa |
|---|---|---|
| `open_app(app_name)` | 1486 | Apre un programma (`notepad`, `calc`). Se fallisce, usa Win+R |
| `window_maximize` / `window_minimize` / `window_close` | 1511-1539 | Win+Su, Win+Giù, Alt+F4 |
| `switch_window` | 1541 | Alt+Tab |
| `show_desktop` | 1551 | Win+D |
| `open_file_manager(path)` | 1561 | Apre Esplora File, eventualmente su una cartella |
| `execute_windows_cmd(command)` | 946 | Esegue un comando PowerShell e restituisce l'output |

**Esempio:** aprire il blocco note dall'IA:

```json
{"cmd": "open_app", "app_name": "notepad"}
```

### 5.4 Browser e ricerca

| Funzione | Riga | Cosa fa |
|---|---|---|
| `open_vivaldi(query_or_url)` | 973 | Apre Vivaldi (o il browser di sistema) su un URL o su una ricerca Google |
| `search_and_learn(topic)` | 1000 | Apre la ricerca **e** prende un riassunto da Wikipedia IT/EN o DuckDuckGo, poi lo salva nel database |
| `browse_and_read_page` | 1152 | Copia tutto il testo della pagina (Ctrl+A, Ctrl+C), scorre e salva |
| `click_first_link` | 1059 | Trova con i pixel il primo link blu dei risultati Google e ci clicca |
| `generate_report(topic)` | 1105 | Scrive un file in `reports/` con tutto ciò che è stato memorizzato |

**Esempio di ricerca che impara:**

```python
r = requests.get("https://it.wikipedia.org/api/rest_v1/page/summary/Python",
                 timeout=6, headers={"User-Agent": "SmartChaosAgent/1.0"})
extract = r.json().get("extract", "")
agent_memory.store("KNOWLEDGE", extract)   # ora sta nel database
```

### 5.5 Sistema e diagnostica

| Funzione | Riga | Cosa fa |
|---|---|---|
| `system_health_check()` | 1237 | Controlla Ollama, risoluzione schermo e database |
| `ensure_ollama_alive()` | 1222 | Se Ollama non risponde, prova ad avviarlo |
| `scan_pc_filesystem(target_path)` | 1306 | Conta file e cartelle in Desktop, Documenti, Download e spazio dei dischi |
| `get_system_info()` | 1292 | OS, architettura, RAM (Linux) |
| `wait_for_cpu(high, cool)` | 728 | Se la CPU supera la soglia, pausa e fa garbage collection |
| `prune_old_screenshots()` | 751 | Cancella da `outputs/` gli screenshot più vecchi di 3 minuti |
| `mic_listen(duration)` | 1274 | Ascolta il microfono e trascrive con Google (it-IT) |
| `speak(text)` | 2552 | Legge il testo ad alta voce (gTTS + pygame) |

### 5.6 Visione (il "vedere")

| Funzione | Riga | Cosa fa |
|---|---|---|
| `capture_screen()` | 2538 | Salva uno screenshot e ne restituisce il percorso |
| `read_screen_text()` | 1608 | Analisi rapida: luminosità e densità di bordi |
| `vision_analyze_screen()` | 1664 | Colori dominanti, contrasto, quadranti, elementi UI |
| `vision_find_buttons()` | 1739 | Trova rettangoli che sembrano pulsanti |
| `vision_detect_changes()` | 1782 | Confronta con il frame precedente: cosa è cambiato |
| `vision_ocr_region(x, y, w, h)` | 1836 | Legge il testo in una zona precisa dello schermo |
| `move_to_text(text)` / `vision_click(text)` | 1381 / 1412 | Trova una parola con Tesseract e ci sposta/clicca sopra |
| `vision_smart_click(region)` | 1878 | Clicca su `center`, `button`, `bright` o `changed` |
| `webcam_analyze_objects()` | 1931 | Webcam con YOLO (se installato) o rilevamento volti |
| `vision_color_picker(x, y)` | 2017 | Legge il colore RGB di un pixel |

**Esempio completo di "vedi e clicca":**

```python
def vision_click(target_text):
    res = move_to_text(target_text)       # 1. trova la parola
    if "puntato" in res:                  # 2. se l'ha trovata...
        return click_mouse()              # 3. ...clicca
    return res
```

### 5.7 File

`apri_file`, `leggi_file` (riga 2208), `cerca_file` (2368) e `impara_da_file` (2319) lavorano sui file dell'utente. `leggi_file` limita il testo a 3000 caratteri per non riempire il contesto dell'IA.

### 5.8 Alimentazione

`spegni_pc`, `riavvia_pc`, `sospendi_pc`, `blocca_pc`, `annulla_spegnimento` (righe 2410-2475). Usano comandi di sistema Windows. Vedi la nota di sicurezza al §10.

### 5.9 Codice generato dall'IA

`scrivi_ed_esegui_codice(codice_python, nome_script)` (riga 2477) salva codice prodotto dall'IA in un file ed è pensata per eseguirlo. **È la funzione più pericolosa del file**: vedi §10.

### 5.10 Il cervello: `ai_decision`

È la funzione che costruisce il **prompt** e chiama Ollama. La versione attiva è alla riga **3449**. Contiene:

- `ai_role`: la personalità in una riga.
- `json_format`: l'esempio di formato che l'IA deve rispettare.
- `ai_goals`: l'elenco di *tutti* i comandi disponibili, uno per riga, come frasi del tipo *"Usa 'move' con coordinate 'x' e 'y'..."*.

**Questo è il punto più importante da capire:** l'IA conosce un comando solo se lo trova in `ai_goals`. Se aggiungi una funzione in Python ma non la scrivi qui, l'IA non la userà mai.

---

## 6. Come aggiungere una funzionalità (passo per passo)

Esempio: vogliamo un comando `ora_corrente` che dice che ore sono.

### Passo 1 — Scrivi la funzione

Mettila vicino alle funzioni simili (per esempio dopo `get_system_info`, riga ~1304):

```python
def ora_corrente():
    """Restituisce l'ora attuale del PC."""
    import datetime
    ora = datetime.datetime.now().strftime("%H:%M:%S")
    terminal_log(f"Ora: {ora}", Fore.CYAN)
    return f"Ora attuale: {ora}"
```

Regole pratiche:
- Ritorna **sempre una stringa**.
- Se c'è un errore, ritorna una stringa che contiene `Errore` o `FALLITO` (così il feedback loop lo registra come fallimento).
- Per i log usa `terminal_log(testo, colore)`, non `print`.

### Passo 2 — Collegala al "braccio"

Cerca `elif cmd == 'click'` (riga ~4193) dentro `singolo_operaio` e aggiungi una riga nella catena:

```python
elif cmd == 'ora_corrente': res = ora_corrente()
```

Opzionale ma consigliato: aggiungi anche un annuncio vocale nel dizionario `announcements` (riga ~4114):

```python
'ora_corrente': "Controllo l'ora",
```

### Passo 3 — Registrala nel registro dei tool

Vicino alle altre `agent_tools.register(...)` (righe 683-712 o 1626-1642):

```python
agent_tools.register("ora_corrente", "Mostra l'ora attuale del PC", {})
```

### Passo 4 — Insegnala all'IA

In `ai_decision`, dentro la lista `ai_goals` (riga ~3458), aggiungi una frase:

```python
"Usa 'ora_corrente' per sapere che ore sono",
```

### Passo 5 — Prova

1. Avvia il programma.
2. Osserva nel terminale la riga `AZIONE Eseguita: ora_corrente`.
3. Se non compare mai, l'IA non sta scegliendo il comando: controlla il passo 4 e il prompt.

Puoi anche provare la funzione da sola, senza IA, per capire se il problema è il codice o il ragionamento:

```python
# In fondo al file, prima di if __name__ == "__main__":
print(ora_corrente())
```

Ricordati di rimuoverla dopo.

---

## 7. Come cambiare il comportamento senza scrivere codice

| Vuoi... | Dove intervenire |
|---|---|
| Dare un obiettivo all'agente | Scrivi nella finestra **OBJ>** oppure modifica `obiettivi.txt` (una riga per obiettivo, le righe con `#` sono ignorate) |
| Cambiare la personalità o il tono | `ai_role` in `ai_decision` (riga ~3454) |
| Cambiare cosa l'IA sa fare | `ai_goals` in `ai_decision` |
| Cambiare il modello | `OLLAMA_MODEL` (riga 542) oppure lascia `get_active_model()` scegliere (preferenze in riga 552) |
| Velocità o qualità della risposta | `options` nelle chiamate `requests.post` (es. `num_predict`, `temperature`) |
| Colori e font della finestra | `ChaosUI` (riga 3893) |
| Frequenza di pulizia screenshot | `prune_old_screenshots(age_seconds=180)` (riga 751) |
| Soglie CPU | `wait_for_cpu(high_threshold=90, cool_threshold=70)` (riga 728) |
| Suoni | Cartella `sounds/` (es. `scoreggia.wav`) |

---

## 8. Il ciclo principale, in breve

`run_smart_chaos` (riga 4535) fa, in ordine:

1. Apre la **HUD** (`ChaosUI`) in un thread.
2. Controlla che Ollama risponda; se no, prova ad avviarlo e aspetta fino a 30 secondi.
3. Fa un "warmup" del modello (una richiesta di prova) per evitare timeout al primo turno.
4. Apre la finestra **OBJ>** in un thread.
5. Entra in `while True:`. Ad ogni turno:
   - incrementa `turn`;
   - ogni 5 turni pulisce gli screenshot vecchi;
   - legge l'obiettivo;
   - chiama `ai_decision`;
   - esegue le azioni con `singolo_operaio`, una dopo l'altra, con una piccola pausa (0.05 s);
   - scrive il ragionamento in `ragionamento.log`.

Esiste anche una **modalità gioco** (`_jda_turbo_play`, riga 379) che salta il ragionamento lento e muove tasti e mouse in base a ciò che vede: è la parte che alimenta `jda_learn_log.json`.

---

## 9. Errori comuni e come capirli

| Sintomo | Causa probabile | Cosa controllare |
|---|---|---|
| `Ollama non disponibile` | Il server non è partito | Lancia `ollama serve` a mano; controlla `http://127.0.0.1:11434` nel browser |
| `Errore scroll mouse` / `Click fallito` | pyautogui non ha accesso al mouse, o la finestra è in un'altra modalità | Prova a muovere il mouse a mano; verifica che non ci siano altri programmi che bloccano input |
| L'IA non usa il tuo comando | Manca la voce in `ai_goals` | Vedi passo 4 della §6 |
| Nessuna azione eseguita (nessun `AZIONE Eseguita`) | Nome del comando diverso (`click_mouse` invece di `click`) | Il nome nel JSON deve essere quello del `cmd ==` in `singolo_operaio`. Il file non stampa un avviso per i comandi sconosciuti: semplicemente non fa nulla |
| Il programma parte ma niente scritto nel log | Errore silenzioso in una funzione | Guarda il terminale; molte funzioni catturano l'errore e restituiscono un testo |
| `Errore tabella tool_logs` | `agent_memory.db` non scrivibile | Chiudi altri programmi che lo usano |
| Errore di percorso Tesseract o Ollama | Percorsi scritti a mano (es. `C:\Users\BLUE-TERMINAL\...`) | Sostituisci con il tuo percorso (vedi §10) |

Per diagnosticare, leggi il file `smart_chaos.log` e il `ragionamento.log` nella stessa cartella.

---

## 10. Cose da sapere prima di modificare (importanti)

Queste note sono oggettive e servono a non sorprenderti:

1. **La whitelist non viene applicata.** `ToolRegistry` contiene una lista `whitelist` (riga 671), ma `check_permission` restituisce sempre `True` (riga 679). Quindi la lista è solo informativa.

2. **`ai_decision` è definita due volte.** Una alla riga 3201 e una alla riga 3449. In Python vince l'ultima definizione, quindi quella attiva è la seconda. Se modifichi la prima, non cambierà nulla. Puoi eliminarla in sicurezza dopo aver fatto un backup.

3. **Percorsi scritti a mano.** Il file contiene percorsi dell'utente specifico (es. `C:\Users\BLUE-TERMINAL\AppData\Local\Vivaldi\...`, riga 964, e Ollama alla riga 4558). Se usi il programma su un altro PC, cambiali o rendili relativi.

4. **Funzioni che controllano il PC.** Il file può muovere il mouse, premere tasti, spegnere o riavviare il computer (`spegni_pc`, riga 2410), eseguire comandi PowerShell (`execute_windows_cmd`) e scrivere ed eseguire codice generato dall'IA (`scrivi_ed_esegui_codice`, riga 2477). Un errore del modello può avere effetti reali. Testa sempre con `forza=False` e un ritardo. Attenzione: alla riga 458 il file imposta `pyautogui.FAILSAFE = False`, quindi **spostare il mouse nell'angolo dello schermo NON ferma il programma**. Per fermarlo usa la chiusura della finestra del terminale o il Ctrl+C nel terminale.

5. **Funzioni di rete e sicurezza offensiva.** `brute_force_attack` (riga 3144), `scan_ports`, `auto_exploit` (riga 4014) e `generate_custom_payload` (riga 4031) servono a sondare e attaccare host. Usale **solo** su macchine di tua proprietà o per le quali hai un'autorizzazione scritta. Non le estendere verso sistemi di terzi.

6. **Il file non è in ordine con git.** Il file risulta modificato e non committato nel repository (`git status`). Prima di cambiarlo, fai una copia o un commit, così puoi tornare indietro.

7. **Le funzioni "decorative" sono disattivate.** Nel `start_hud_overlay` (righe 3084-3090) i thread di horror, musica e jumpscare sono commentati. Non ti preoccupare se li vedi nel codice: non partono.

---

## 11. Glossario minimo

- **Tool / comando (`cmd`)**: un'azione che l'IA può chiedere (es. `click`, `open_app`).
- **Registro (`ToolRegistry`)**: l'elenco descrittivo dei tool, usato come documentazione.
- **Braccio (`singolo_operaio`)**: esegue un'azione alla volta.
- **Cervello (`ai_decision`)**: chiede a Ollama cosa fare e restituisce JSON.
- **Memoria (`AgentMemory`)**: database SQLite dove si salvano successi, errori e conoscenze.
- **Thread**: un "filo" che gira in parallelo (es. la finestra non blocca il ciclo).
- **`mouse_lock`**: serratura che evita che due azioni muovano il mouse insieme.
- **OCR**: lettura del testo da un'immagine (Tesseract).
- **Ollama**: il server locale che esegue il modello linguistico.
- **RAG**: "ricordare" informazioni passate e reinserirle nel prompt.
