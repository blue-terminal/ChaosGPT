# -*- coding: utf-8 -*-
"""
Esempi 04 — Browser, ricerca e sistema di smart_chaos.py

Le funzioni che aprono il browser, cliccano, usano il microfono o cambiano il volume
sono disattivate finché AZIONI_FISICHE è False (in _comune.py).
"""
from _comune import ex, HERE
import smart_chaos as sc

print("=== 04. BROWSER, RICERCA, SISTEMA ===\n")

# --- get_vivaldi_path() --------------------------------------------------------
# Cosa fa: cerca il file vivaldi.exe nelle cartelle tipiche di Windows.
# Perché: se Vivaldi non c'è, open_vivaldi usa il browser predefinito.
ex("get_vivaldi_path", False, sc.get_vivaldi_path)

# --- open_vivaldi(query_or_url) ------------------------------------------------
# Cosa fa: apre un URL direttamente, oppure fa una ricerca Google con il testo dato.
# Se la stringa è vuota apre semplicemente Google.
ex("open_vivaldi", True, sc.open_vivaldi, "")

# --- search_and_learn(topic) ---------------------------------------------------
# Cosa fa: apre la ricerca nel browser E prende un riassunto da Wikipedia
#          (o DuckDuckGo), poi lo salva nella memoria.
# Perché: l'agente "impara" qualcosa su un argomento.
ex("search_and_learn", True, sc.search_and_learn, "Python (linguaggio)")

# --- browse_and_read_page(query_or_url, scroll_steps) --------------------------
# Cosa fa: apre una pagina, copia il testo con Ctrl+A/Ctrl+C, scorre e salva.
# Perché: legge una pagina come farebbe una persona.
ex("browse_and_read_page", True, sc.browse_and_read_page, "Python", 1)

# --- click_first_link() --------------------------------------------------------
# Cosa fa: cerca nello screenshot una riga di link blu (tipica dei risultati Google) e ci clicca.
# Perché: entra nel primo risultato senza sapere le coordinate.
ex("click_first_link", True, sc.click_first_link)

# --- generate_report(topic) ----------------------------------------------------
# Cosa fa: scrive un file in reports/ con tutte le conoscenze memorizzate.
ex("generate_report", False, sc.generate_report, "esempio")

# --- scan_pc_filesystem(target_path) -------------------------------------------
# Cosa fa: conta file e cartelle in Desktop, Documenti, Download e mostra lo spazio dei dischi.
# Perché: l'agente sa quanto spazio c'è e cosa contiene il PC. È sola lettura.
ex("scan_pc_filesystem", False, sc.scan_pc_filesystem, None)

# --- volume_control(level) -----------------------------------------------------
# Cosa fa: imposta il volume di sistema con amixer (funziona su Linux, non su Windows).
# Nota: su Windows non farà nulla; è stata scritta per Linux.
ex("volume_control", True, sc.volume_control, 30)

# --- mic_listen(duration) ------------------------------------------------------
# Cosa fa: ascolta il microfono per N secondi e trascrive ciò che sente (Google, italiano).
# Perché: permette all'agente di "sentire" l'ambiente.
ex("mic_listen", True, sc.mic_listen, 3)

# --- get_system_info() ----------------------------------------------------------
# Già visto in 01: qui solo per completezza, restituisce info di sistema.
ex("get_system_info", False, sc.get_system_info)

# --- ensure_ollama_alive() ------------------------------------------------------
# Già visto in 01: controlla e, se serve, avvia Ollama.
# Non lo ripetiamo qui per non avviare processi due volte.
