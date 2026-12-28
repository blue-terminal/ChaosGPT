# -*- coding: utf-8 -*-
"""
Esempi 05 — Visione artificiale di smart_chaos.py

Le funzioni che spostano il mouse o cliccano, e quelle che usano la webcam,
sono disattivate finché AZIONI_FISICHE è False (in _comune.py).
Le altre leggono lo schermo e non fanno nulla di visibile.
"""
from _comune import ex
import smart_chaos as sc

print("=== 05. VISIONE ===\n")

# --- capture_screen() ----------------------------------------------------------
# Cosa fa: salva uno screenshot e restituisce il percorso del file.
# Perché: è la materia prima di tutte le altre funzioni di visione.
ex("capture_screen", False, sc.capture_screen)

# --- _screen_to_cv() -----------------------------------------------------------
# Cosa fa: fa uno screenshot e lo converte nel formato di OpenCV (array BGR).
# Nota: il nome inizia con _ perché è uso interno; qui lo usiamo per dimostrarlo.
frame = sc._screen_to_cv()
print(f"_screen_to_cv -> immagine di forma {None if frame is None else frame.shape}")

# --- vision_analyze_screen() ---------------------------------------------------
# Cosa fa: misura luminosità, contrasto, colore dominante, zone attive e numero di
#          elementi che sembrano interfaccia (pulsanti, finestre).
# Perché: l'agente capisce se lo schermo è cambiato o è fermo.
ex("vision_analyze_screen", False, sc.vision_analyze_screen)

# --- vision_find_buttons() -----------------------------------------------------
# Cosa fa: cerca rettangoli che sembrano pulsanti e ne restituisce il centro.
ex("vision_find_buttons", False, sc.vision_find_buttons)

# --- vision_detect_changes() ---------------------------------------------------
# Cosa fa: confronta lo schermo con l'ultimo screenshot salvato e dice cosa è cambiato.
# Perché: al primo giro salva e basta; dal secondo giro confronta.
ex("vision_detect_changes", False, sc.vision_detect_changes)
ex("vision_detect_changes (secondo giro)", False, sc.vision_detect_changes)

# --- vision_ocr_region(x, y, width, height) ------------------------------------
# Cosa fa: legge il testo in una zona precisa dello schermo (es. barra del titolo).
# Perché: più veloce di leggere tutto lo schermo.
ex("vision_ocr_region", False, sc.vision_ocr_region, 0, 0, 400, 100)

# --- color_picker: vision_color_picker(x, y) -----------------------------------
# Cosa fa: legge il colore RGB del pixel in (x, y) e lo classifica (rosso, verde...).
# Perché: distingue un pulsante attivo da uno spento, per esempio.
ex("vision_color_picker", False, sc.vision_color_picker, 10, 10)

# --- move_to_text(target_text) -------------------------------------------------
# Cosa fa: trova una parola nello schermo con Tesseract e sposta il mouse sopra.
# Nota: muove il mouse, quindi è un'azione fisica.
ex("move_to_text", True, sc.move_to_text, "Start")

# --- vision_click(target_text) -------------------------------------------------
# Cosa fa: come move_to_text, ma poi clicca.
ex("vision_click", True, sc.vision_click, "Start")

# --- vision_smart_click(region) ------------------------------------------------
# Cosa fa: clicca in un punto scelto automaticamente: "center" (centro),
#          "button" (pulsante più grande), "bright" (zona più luminosa), "changed".
ex("vision_smart_click", True, sc.vision_smart_click, "center")

# --- webcam_analyze_objects() --------------------------------------------------
# Cosa fa: fa una foto con la webcam e cerca oggetti (YOLO) o volti (Haar Cascade).
# Perché: l'agente "vede" l'ambiente fisico. Usa la webcam: azione fisica.
ex("webcam_analyze_objects", True, sc.webcam_analyze_objects)

# --- webcam_vision_learn(duration) ---------------------------------------------
# Cosa fa: osserva la webcam per N secondi e registra cosa vede.
ex("webcam_vision_learn", True, sc.webcam_vision_learn, 3)
