# -*- coding: utf-8 -*-
"""
Esempi 01 — Sensori, log, memoria e utilità di base di smart_chaos.py

Ogni blocco ha: una spiegazione in italiano (cosa fa, perché serve) e la chiamata.
Lancia il file con:  python 01_sensori_memoria_e_utilita.py
"""
from _comune import ex, HERE
import smart_chaos as sc
from PIL import Image
import os

print("=== 01. SENSORI, LOG, MEMORIA ===\n")

# --- terminal_log(text, color) -------------------------------------------------
# Cosa fa: stampa un messaggio colorato con l'ora nel terminale e lo aggiunge
#          alla cronologia mostrata nella finestra grafica.
# Perché: al posto di print, così ogni messaggio ha l'ora e il colore giusto.
ex("terminal_log", False, sc.terminal_log, "Messaggio di prova", sc.Fore.GREEN)

# --- get_cpu_percent() ---------------------------------------------------------
# Cosa fa: restituisce l'uso della CPU in percentuale (0-100).
# Perché: serve a wait_for_cpu per decidere se rallentare.
ex("get_cpu_percent", False, sc.get_cpu_percent)

# --- wait_for_cpu(high_threshold, cool_threshold) ------------------------------
# Cosa fa: se la CPU è >= high_threshold (90%) si ferma, libera memoria e aspetta
#          finché scende a <= cool_threshold (70%). Se la CPU è bassa, non fa nulla.
# Perché: evita che l'agente sovraccarichi il PC.
ex("wait_for_cpu", False, sc.wait_for_cpu, 90, 70)

# --- prune_old_screenshots(directory, age_seconds) -----------------------------
# Cosa fa: cancella da una cartella gli screenshot e le voci più vecchi di N secondi.
# Perché: tiene pulita la cartella outputs/ senza riempire il disco.
# Qui usiamo una cartella che NON esiste: così non cancella nulla di reale.
ex("prune_old_screenshots", False, sc.prune_old_screenshots,
   os.path.join(HERE, "cartella_che_non_esiste"), 180)

# --- get_system_info() ---------------------------------------------------------
# Cosa fa: restituisce sistema operativo, architettura e nome host.
# Perché: l'agente può sapere su che macchina sta girando.
ex("get_system_info", False, sc.get_system_info)

# --- get_active_model() --------------------------------------------------------
# Cosa fa: chiede a Ollama quali modelli ha e sceglie il primo della lista preferita.
# Perché: non serve scrivere a mano il nome del modello.
ex("get_active_model", False, sc.get_active_model)

# --- ensure_ollama_alive() -----------------------------------------------------
# Cosa fa: controlla se il server Ollama risponde; se no, prova ad avviarlo con "ollama serve".
# Perché: l'agente non resta bloccato se Ollama si è spento.
# Nota: può avviare un processo, quindi è marcato come azione fisica.
ex("ensure_ollama_alive", True, sc.ensure_ollama_alive)

# --- system_health_check() -----------------------------------------------------
# Cosa fa: riassume stato di Ollama, risoluzione dello schermo e memoria.
# Perché: è il "controllo generale" che l'IA può richiedere con il comando health_check.
ex("system_health_check", True, sc.system_health_check)

# --- get_voice_command() -------------------------------------------------------
# Cosa fa: restituisce il prossimo comando vocale ricevuto dal thread del microfono, o None.
# Perché: il thread vocale riempie una coda; questa funzione la svuota un elemento alla volta.
ex("get_voice_command", False, sc.get_voice_command)

# --- fart_effect() -------------------------------------------------------------
# Cosa fa: riproduce un suono e stampa un messaggio casuale. È un effetto decorativo.
ex("fart_effect", True, sc.fart_effect)

# --- is_tool_running(tool_name) ------------------------------------------------
# Cosa fa: dice se un tool avviato come processo è ancora in esecuzione.
# Perché: evita di avviare due volte lo stesso programma.
ex("is_tool_running", False, sc.is_tool_running, "nessun_tool")

# --- log_tool_start(tool_name, pid) / log_tool_end(tool_name, pid, status) -----
# Cosa fanno: scrivono nella tabella tool_logs l'inizio e la fine di un tool.
# Perché: restano traccia di cosa è stato avviato e come è finito.
# Nota: scrivono una riga di prova nel database; è un'operazione reale ma innocua.
ex("log_tool_start", False, sc.log_tool_start, "esempio_tool", 0)
ex("log_tool_end", False, sc.log_tool_end, "esempio_tool", 0, "completato")

# --- ocr_fallback(image, lang) -------------------------------------------------
# Cosa fa: legge il testo di un'immagine con Tesseract; se Tesseract non c'è,
#          descrive l'immagine con un'analisi dei pixel.
# Perché: è l'occhio dell'agente sul testo. Qui usiamo un'immagine bianca di prova.
immagine_bianca = Image.new("L", (200, 60), 255)
ex("ocr_fallback", False, sc.ocr_fallback, immagine_bianca)

# --- AgentMemory: store, retrieve_recent, retrieve_semantic, backup ------------
# store(mem_type, content): salva un ricordo nel database SQLite.
# Perché: così l'agente non dimentica successi ed errori tra un turno e l'altro.
ex("AgentMemory.store", False, sc.agent_memory.store, "ESEMPIO", "ricordo di prova")

# retrieve_recent(limit): restituisce gli ultimi N ricordi, dal più recente.
# Perché: fornisce all'IA il contesto immediato.
ex("AgentMemory.retrieve_recent", False, sc.agent_memory.retrieve_recent, 3)

# retrieve_semantic(query): cerca ricordi che contengono una parola (ricerca con LIKE).
# Nota: non è vera ricerca per significato, cerca solo il testo.
ex("AgentMemory.retrieve_semantic", False, sc.agent_memory.retrieve_semantic, "ESEMPIO")

# backup(backup_dir): copia a caldo il database in una cartella di backup.
# Perché: proteggere la memoria da perdite o corruzioni.
ex("AgentMemory.backup", False, sc.agent_memory.backup, os.path.join(HERE, "backup_demo"))

# --- ToolRegistry: register, check_permission ----------------------------------
# register(name, description, schema): aggiunge un tool al registro.
# Perché: è la documentazione che l'IA legge per sapere cosa può fare.
ex("ToolRegistry.register", False, sc.agent_tools.register,
   "tool_di_prova", "Tool registrato solo come esempio", {})

# check_permission(cmd_name): oggi restituisce sempre True.
# Nota: la whitelist esiste ma non viene applicata (vedi guida, §10).
ex("ToolRegistry.check_permission", False, sc.agent_tools.check_permission, "move")
