# Esercizi per imparare — dopo aver letto gli esempi

Ogni sezione corrisponde a un file di esempio. Prima leggi il file e le sue spiegazioni, poi fai l'esercizio **senza** guardare la soluzione. Crea i tuoi file di prova dentro questa cartella, con il nome `es_<numero>_<nome>.py`.

Regola d'oro: prima di eseguire qualcosa che tocca il mouse o la tastiera, salva il lavoro e tieni `AZIONI_FISICHE = False`.

---

## Esercizio 01 — Sensori, memoria, utilità

**Obiettivo:** capire come l'agente ricorda le cose e controlla la macchina.

1. Scrivi uno script che salva tre ricordi con `agent_memory.store` (tipo `"TEST"`), poi chiama `retrieve_recent(2)`. Quanti ricordi ottieni? Perché?
2. Chiama `retrieve_semantic("TEST")` e poi `retrieve_semantic("ZZZ_NON_ESISTE")`. Cosa ti restituisce nei due casi? Spiega la differenza.
3. Calcola a mano: se `wait_for_cpu(90, 70)` vede CPU al 95%, quando riprende? Poi scrivi uno script che stampa `get_cpu_percent()` cinque volte e confronta.

**Controllo:** il punto 2 deve restituire un messaggio diverso per il caso "non trovato". Se non succede, rileggi la funzione `retrieve_semantic` nel file.

---

## Esercizio 02 — Mouse

**Obiettivo:** capire coordinate e azioni fisiche.

1. Con `AZIONI_FISICHE = True`, scrivi uno script che porta il mouse in quattro angoli dello schermo (usa `move_mouse`), usando la risoluzione che ti restituisce `pyautogui.size()`.
2. Spiega perché `move_mouse` limita x e y ai bordi dello schermo. Prova con `x=99999` e osserva.
3. Scrivi una funzione tua `doppio_click_al_centro()` che usa `pyautogui.size()` per trovare il centro e poi chiama `double_click`. Nota: questa è un'azione fisica, lanciala solo quando sei pronto.

**Controllo:** il mouse deve finire esattamente al centro dello schermo.

---

## Esercizio 03 — Tastiera, finestre, appunti

**Obiettivo:** capire la differenza tra digitare e incollare.

1. Scrivi `"àèìòù"` con `type_text` e poi con `keyboard_write`. Cosa cambia? Perché con `keyboard_write` alcuni caratteri possono comportarsi diversamente?
2. Usa `clipboard_set("prova")` e poi `clipboard_get()`. Poi copia un altro testo con Windows e richiama `clipboard_get()`. Cosa succede?
3. Spiega perché `window_close` è commentato nell'esempio. Quale rischio corre il tuo lavoro se lo attivi per sbaglio?

**Controllo:** la risposta al punto 2 deve riflettere il testo che hai copiato *per ultimo*, non quello che hai impostato tu.

---

## Esercizio 04 — Browser, ricerca, sistema

**Obiettivo:** capire come l'agente "impara" dal web.

1. Chiama `search_and_learn("Roma")` e guarda la memoria con `retrieve_recent(1)`. Cosa è stato salvato? Da quale fonte?
2. Cambia il testo in una parola inventata (es. `"xyzabc"`). Quale fonte viene usata? Il codice ha un ordine di tentativi: quale?
3. Spiega cosa succede in `search_and_learn` se la rete è spenta.

**Controllo:** per il punto 3 devi indicare il ramo del codice che restituisce il testo "Navigato su ... Finestra aperta".

---

## Esercizio 05 — Visione

**Obiettivo:** capire cosa "vede" l'agente.

1. Chiama `vision_analyze_screen()` due volte, con qualcosa di diverso sullo schermo tra le due chiamate. Il risultato cambia? Quale campo cambia di più?
2. Usa `vision_ocr_region` su una zona di 300×100 pixel dove c'è una parola scritta. Il risultato è corretto? Se no, perché secondo te? (Suggerimento: guarda cosa fa la funzione prima di passare a Tesseract.)
3. Scrivi una funzione `colore_al_centro()` che usa `vision_color_picker` con le coordinate del centro dello schermo. Stampa il nome del colore.

**Controllo:** il punto 3 deve restituire un colore coerente con lo sfondo che vedi.

---

## Esercizio 06 — File, AI, pianificatore

**Obiettivo:** capire come l'IA viene trasformata in azioni.

1. Dai a `extract_and_parse_json` tre stringhe: una con JSON pulito, una con frasi prima e dopo, una senza JSON. Cosa restituisce ciascuna? Dove si trova il limite?
2. Chiama `review_action` con un risultato che contiene la parola `FALLITO` in minuscolo (`fallito`). La funzione lo riconosce? Spiega perché il codice converte tutto in maiuscolo.
3. Scrivi un piccolo elenco di tre `cmd` validi e uno inventato, poi passali a `singolo_operaio` (con azioni di sola lettura, come `clipboard_get`). Cosa succede con quello inventato? Hai notato un avviso? Perché?

**Controllo:** per il punto 3 devi scrivere per iscritto cosa il programma fa con il comando sconosciuto, e perché non avvisa.

---

## Esercizio 07 — Funzioni non eseguite (solo lettura)

**Obiettivo:** leggere il codice in modo critico, senza eseguirlo.

Nessun esperimento pratico in questo file. Compito:

1. Scrivi, per ogni funzione elencata, una frase su *perché* sarebbe rischioso eseguirla senza controlli.
2. Scegli una funzione di questo elenco e spiega come renderesti il suo uso più sicuro (esempio: chiedere conferma, limitare il tempo, un log).
3. Rispondi: perché un agente che genera codice (`scrivi_ed_esegui_codice`) deve avere un controllo umano prima dell'esecuzione?

**Controllo:** le risposte devono parlare di rischi e controlli, non di come usare la funzione.

---

## Dopo tutti gli esercizi

Scrivi in un file `riepilogo.txt`: quale esercizio ti è sembrato più difficile, e perché. Poi rileggi solo la sezione dell'esempio collegata e controlla che la tua idea fosse giusta.
