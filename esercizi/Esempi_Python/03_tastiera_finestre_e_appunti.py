# -*- coding: utf-8 -*-
"""
Esempi 03 — Tastiera, finestre e appunti di smart_chaos.py

Le funzioni marcate come azioni fisiche scrivono, premono tasti o cambiano finestra.
Restano disattivate finché AZIONI_FISICHE è False (in _comune.py).
ATTENZIONE: window_close chiude la finestra attiva (Alt+F4): salva prima il lavoro.
"""
from _comune import ex, HERE
import smart_chaos as sc

print("=== 03. TASTIERA, FINESTRE, APPUNTI ===\n")

# --- type_text(text) -----------------------------------------------------------
# Cosa fa: copia il testo negli appunti e incolla con Ctrl+V.
# Perché: funziona anche con accenti e simboli, che la tastiera virtuale non sa digitare.
ex("type_text", True, sc.type_text, "ciao dal libro")

# --- press_key(key) ------------------------------------------------------------
# Cosa fa: preme un tasto singolo (enter, esc, tab, space, backspace, up, down...).
ex("press_key", True, sc.press_key, "esc")

# --- hotkey(*keys) -------------------------------------------------------------
# Cosa fa: premi più tasti insieme, es. Ctrl+A.
# Perché: scorciatoie che altrimenti richiederebbero più chiamate.
ex("hotkey", True, sc.hotkey, "ctrl", "a")

# --- keyboard_write(text, interval) --------------------------------------------
# Cosa fa: scrive lettera per lettera con pause casuali, come una persona.
# Perché: più lento ma più "naturale" del tipo_text.
ex("keyboard_write", True, sc.keyboard_write, "prova", 0.04)

# --- select_all() / copy_text_clipboard() / paste_from_clipboard() / cut_text_clipboard()
# Cosa fanno: Ctrl+A, Ctrl+C, Ctrl+V, Ctrl+X nell'elemento attivo.
ex("select_all", True, sc.select_all)
ex("copy_text_clipboard", True, sc.copy_text_clipboard)
ex("paste_from_clipboard", True, sc.paste_from_clipboard)
ex("cut_text_clipboard", True, sc.cut_text_clipboard)

# --- type_and_confirm(text) ----------------------------------------------------
# Cosa fa: scrive il testo e preme Invio.
# Perché: per barre di ricerca e form che si inviano con Invio.
ex("type_and_confirm", True, sc.type_and_confirm, "ricerca di prova")

# --- clipboard_set(text) / clipboard_get() ------------------------------------
# clipboard_set: mette un testo negli appunti senza incollarlo.
# clipboard_get: legge cosa c'è negli appunti in questo momento.
# Nota: sono innocui, non premono tasti.
ex("clipboard_set", False, sc.clipboard_set, "testo messo negli appunti")
ex("clipboard_get", False, sc.clipboard_get)

# --- open_app(app_name) --------------------------------------------------------
# Cosa fa: apre un programma per nome (notepad, calc, mspaint...).
# Se il comando diretto fallisce, prova con Win+R.
ex("open_app", True, sc.open_app, "notepad")

# --- window_maximize() / window_minimize() / window_close() ---------------------
# Cosa fanno: Win+Su (massimizza), Win+Giù (minimizza), Alt+F4 (chiude).
# Perché: gestione della finestra attiva senza il mouse.
ex("window_maximize", True, sc.window_maximize)
ex("window_minimize", True, sc.window_minimize)
# window_close è lasciato commentato per non chiudere per sbaglio il tuo lavoro:
# ex("window_close", True, sc.window_close)

# --- switch_window() / show_desktop() -----------------------------------------
# switch_window: Alt+Tab, passa alla finestra successiva.
# show_desktop: Win+D, mostra il desktop.
ex("switch_window", True, sc.switch_window)
ex("show_desktop", True, sc.show_desktop)

# --- open_file_manager(path) ---------------------------------------------------
# Cosa fa: apre Esplora File, eventualmente su una cartella.
# Qui apriamo la cartella dell'esempio.
ex("open_file_manager", True, sc.open_file_manager, HERE)

# --- execute_windows_cmd(command) ----------------------------------------------
# Cosa fa: esegue un comando PowerShell e restituisce il suo output.
# Perché: per leggere informazioni dal sistema. Qui un comando di sola lettura.
ex("execute_windows_cmd", False, sc.execute_windows_cmd, "Get-Date")

# --- take_screenshot_named(name) ----------------------------------------------
# Cosa fa: salva uno screenshot in outputs/ con un nome e l'ora.
ex("take_screenshot_named", False, sc.take_screenshot_named, "esempio")

# --- read_screen_text() --------------------------------------------------------
# Cosa fa: analisi veloce dello schermo: luminosità e quantità di bordi.
# Non è OCR: dice se lo schermo è pieno o vuoto, non legge le parole.
ex("read_screen_text", False, sc.read_screen_text)
