# -*- coding: utf-8 -*-
"""
Esempi 02 — Mouse di smart_chaos.py

ATTENZIONE: queste funzioni muovono davvero il mouse e cliccano.
Restano disattivate finché AZIONI_FISICHE è False (in _comune.py).
Per provarle: salva il lavoro, metti AZIONI_FISICHE = True, lancia il file.
Il click agisce su ciò che c'è sotto il puntatore.
"""
from _comune import ex
import smart_chaos as sc

print("=== 02. MOUSE ===\n")

# --- move_mouse(x, y, duration) ------------------------------------------------
# Cosa fa: sposta il mouse alle coordinate assolute (x, y) in duration secondi.
# Perché: è il modo base per puntare un elemento dello schermo.
# Nota: x e y sono limitati ai bordi dello schermo dalla funzione stessa.
ex("move_mouse", True, sc.move_mouse, 500, 400, 0.5)

# --- move_relative(dx, dy, duration) -------------------------------------------
# Cosa fa: sposta il mouse di dx pixel in orizzontale e dy in verticale, rispetto a dove si trova.
# Perché: utile quando non si conoscono le coordinate assolute.
ex("move_relative", True, sc.move_relative, 40, 0, 0.3)

# --- click_mouse(x, y) ---------------------------------------------------------
# Cosa fa: click sinistro. Con x e y muove prima il mouse lì; senza, clicca dove si trova.
# Perché: l'azione più comune dell'agente.
ex("click_mouse", True, sc.click_mouse)

# --- double_click(x, y) --------------------------------------------------------
# Cosa fa: doppio click, per aprire icone o file.
ex("double_click", True, sc.double_click)

# --- triple_click(x, y) --------------------------------------------------------
# Cosa fa: triplo click, per selezionare un'intera riga o un paragrafo.
ex("triple_click", True, sc.triple_click)

# --- right_click_mouse(x, y) ---------------------------------------------------
# Cosa fa: click destro, apre il menu contestuale.
ex("right_click_mouse", True, sc.right_click_mouse)

# --- middle_click(x, y) --------------------------------------------------------
# Cosa fa: click con la rotella, spesso usato per aprire un link in una nuova scheda.
ex("middle_click", True, sc.middle_click)

# --- drag_mouse(x, y, duration, button) ----------------------------------------
# Cosa fa: trascina tenendo premuto il pulsante fino a (x, y).
# Perché: per spostare file, finestre o elementi.
ex("drag_mouse", True, sc.drag_mouse, 300, 300, 0.5, "left")

# --- scroll_mouse(amount) ------------------------------------------------------
# Cosa fa: scorre la rotella. Valori positivi salgono, negativi scendono.
# Perché: per leggere pagine lunghe.
ex("scroll_mouse", True, sc.scroll_mouse, -300)
