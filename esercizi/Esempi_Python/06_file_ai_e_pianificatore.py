# -*- coding: utf-8 -*-
"""
Esempi 06 — File, intelligenza artificiale, parsing e pianificatore di smart_chaos.py

Le funzioni che chiamano Ollama non toccano il PC: ricevono solo risposte.
Le uniche azioni fisiche sono l'apertura di file/voce e percepisci/leggi_e_rispondi
che digitano la risposta generata: restano disattivate finché AZIONI_FISICHE è False.
"""
from _comune import ex, DEMO, HERE
import smart_chaos as sc

print("=== 06. FILE, AI, PARSING, PIANIFICATORE ===\n")

# --- apri_file(percorso) -------------------------------------------------------
# Cosa fa: apre un file con il programma predefinito di Windows.
ex("apri_file", True, sc.apri_file, DEMO)

# --- leggi_file(percorso, max_chars) -------------------------------------------
# Cosa fa: restituisce il testo di un file, tagliato a max_chars caratteri.
# Perché: il limite evita di riempire il contesto dell'IA con file enormi.
ex("leggi_file", False, sc.leggi_file, DEMO, 100)

# --- impara_da_file(percorso) --------------------------------------------------
# Cosa fa: legge il file e lo salva nella memoria dell'agente come conoscenza.
ex("impara_da_file", False, sc.impara_da_file, DEMO)

# --- cerca_file(pattern, cartella) ---------------------------------------------
# Cosa fa: cerca file il cui nome corrisponde al pattern (es. "*.txt") in una cartella.
ex("cerca_file", False, sc.cerca_file, "demo*.txt", HERE)

# --- ai_decision(context, history) ---------------------------------------------
# Cosa fa: manda il contesto a Ollama e riceve una lista di azioni in JSON.
# Nota: qui NON esegue le azioni, le mostra soltanto.
ex("ai_decision", False, sc.ai_decision, "Stato: test di prova", [])

# --- extract_and_parse_json(text) ----------------------------------------------
# Cosa fa: estrae il JSON da un testo che può contenere parole attorno al JSON.
# Perché: l'IA spesso scrive frasi prima e dopo il JSON.
ex("extract_and_parse_json", False, sc.extract_and_parse_json,
   'Ecco la risposta: {"actions": [{"cmd": "click"}]} grazie')

# --- _parse_natural_language(text) ---------------------------------------------
# Cosa fa: se l'IA risponde in linguaggio naturale, prova a trasformare la frase in azioni.
ex("_parse_natural_language", False, sc._parse_natural_language, "apri notepad")

# --- _parse_freefall_commands(raw_text) ----------------------------------------
# Cosa fa: interpreta righe di comandi in formato libero ("freefall") e le converte in azioni.
ex("_parse_freefall_commands", False, sc._parse_freefall_commands, "click\nscroll -3")

# --- TaskPlanner.generate_plan(objective, context) -----------------------------
# Cosa fa: chiede a Ollama di scomporre un obiettivo in passi; se fallisce, ne mette uno solo.
# Perché: l'agente lavora per passi invece che a caso.
ex("TaskPlanner.generate_plan", False, sc.agent_planner.generate_plan,
   "Cerca un argomento", "Nessun contesto particolare")

# --- TaskPlanner.review_action(action, result) ---------------------------------
# Cosa fa: controlla il risultato di un'azione: se contiene ERRORE o FALLITO la registra
#          come errore, altrimenti come successo. Restituisce True o False.
# Perché: è il "feedback loop": l'agente impara dai propri fallimenti.
ex("TaskPlanner.review_action (successo)", False, sc.agent_planner.review_action,
   "click", "Click eseguito a 500,400")
ex("TaskPlanner.review_action (errore)", False, sc.agent_planner.review_action,
   "click", "Click fallito: nessun display")

# --- singolo_operaio(decision) -------------------------------------------------
# Cosa fa: riceve UNA azione (un dizionario con "cmd") ed esegue la funzione giusta.
# Perché: è il "braccio" del programma. Qui usiamo un'azione innocua di sola lettura.
ex("singolo_operaio", False, sc.singolo_operaio, {"cmd": "clipboard_get"})

# --- percepisci_e_rispondi(context_hint) ---------------------------------------
# Cosa fa: legge il testo a schermo con OCR, chiede all'IA una risposta e la digita.
# Nota: digita davvero. Azione fisica.
ex("percepisci_e_rispondi", True, sc.percepisci_e_rispondi, "esempio")

# --- leggi_e_rispondi(x, y, width, height) -------------------------------------
# Cosa fa: come il precedente, ma legge solo una zona dello schermo.
ex("leggi_e_rispondi", True, sc.leggi_e_rispondi, 0, 0, 400, 200)

# --- speak(text) ---------------------------------------------------------------
# Cosa fa: genera un file audio con gTTS e lo fa ascoltare con pygame.
# Nota: suona. Azione fisica.
ex("speak", True, sc.speak, "Ciao dal libro")

# --- capture_screen è già in 05 ---
