"""
AI Vision Mouse - Computer Vision + Controllo Mouse Autonomo
Analizza lo schermo in tempo reale e controlla il mouse con l'IA.
"""

import cv2
import numpy as np
import pyautogui
import time
import threading
import tkinter as tk
from PIL import Image, ImageTk
import sys
import os

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.02

class AIVisionMouse:
    def __init__(self):
        self.running = False
        self.mode = "analisi"  # analisi, segui_movimento, trova_pulsanti, trova_testo
        self.last_frame = None
        self.detected_elements = []
        self.target = None
        self.log_lines = []

    def screenshot_to_cv(self):
        screenshot = pyautogui.screenshot()
        frame = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
        return frame

    def analizza_schermo(self, frame):
        h, w = frame.shape[:2]
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        brightness = float(np.mean(gray))
        contrast = float(np.std(gray))
        edges = cv2.Canny(gray, 50, 150)
        edge_pct = float(np.sum(edges > 0)) / (h * w) * 100
        b, g, r = [float(np.mean(frame[:,:,i])) for i in range(3)]
        dominant = "rosso" if r > g and r > b else ("verde" if g > b else "blu")
        return {
            "risoluzione": f"{w}x{h}",
            "luminosita": f"{brightness:.0f}/255",
            "contrasto": f"{contrast:.0f}",
            "colore_dominante": dominant,
            "bordi": f"{edge_pct:.1f}%"
        }

    def trova_pulsanti(self, frame):
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        thresh = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                        cv2.THRESH_BINARY_INV, 11, 2)
        kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (5, 5))
        dilated = cv2.dilate(thresh, kernel, iterations=2)
        contours, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        buttons = []
        for cnt in sorted(contours, key=cv2.contourArea, reverse=True)[:20]:
            x, y, bw, bh = cv2.boundingRect(cnt)
            area = bw * bh
            aspect = bw / max(bh, 1)
            if 1500 < area < 150000 and 1.2 < aspect < 15:
                cx, cy = x + bw // 2, y + bh // 2
                buttons.append({"x": cx, "y": cy, "w": bw, "h": bh})
        return buttons

    def rileva_movimento(self, frame):
        if self.last_frame is None:
            self.last_frame = frame.copy()
            return []

        if frame.shape != self.last_frame.shape:
            self.last_frame = cv2.resize(self.last_frame, (frame.shape[1], frame.shape[0]))

        diff = cv2.absdiff(self.last_frame, frame)
        gray_diff = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
        _, thresh = cv2.threshold(gray_diff, 30, 255, cv2.THRESH_BINARY)
        contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        movements = []
        for cnt in sorted(contours, key=cv2.contourArea, reverse=True)[:5]:
            x, y, bw, bh = cv2.boundingRect(cnt)
            if bw * bh > 1000:
                cx, cy = x + bw // 2, y + bh // 2
                movements.append({"x": cx, "y": cy, "area": bw * bh})

        self.last_frame = frame.copy()
        return movements

    def trova_aree_colore(self, frame, colore="rosso"):
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        ranges = {
            "rosso": [(np.array([0, 100, 100]), np.array([10, 255, 255])),
                      (np.array([160, 100, 100]), np.array([180, 255, 255]))],
            "verde": [(np.array([35, 100, 100]), np.array([85, 255, 255]))],
            "blu": [(np.array([100, 100, 100]), np.array([130, 255, 255]))],
            "giallo": [(np.array([20, 100, 100]), np.array([35, 255, 255]))],
        }
        color_ranges = ranges.get(colore, ranges["rosso"])
        mask = None
        for lower, upper in color_ranges:
            m = cv2.inRange(hsv, lower, upper)
            mask = m if mask is None else cv2.bitwise_or(mask, m)

        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        areas = []
        for cnt in sorted(contours, key=cv2.contourArea, reverse=True)[:10]:
            x, y, bw, bh = cv2.boundingRect(cnt)
            if bw * bh > 500:
                areas.append({"x": x + bw // 2, "y": y + bh // 2, "w": bw, "h": bh})
        return areas

    def muovi_mouse_a(self, x, y, durata=0.3):
        sw, sh = pyautogui.size()
        x = max(0, min(int(x), sw - 1))
        y = max(0, min(int(y), sh - 1))
        pyautogui.moveTo(x, y, duration=durata)
        return f"Mouse -> ({x}, {y})"

    def click_a(self, x, y):
        self.muovi_mouse_a(x, y, 0.2)
        pyautogui.click()
        return f"Click -> ({x}, {y})"

    def log(self, msg):
        ts = time.strftime("[%H:%M:%S]")
        line = f"{ts} {msg}"
        print(line)
        self.log_lines.append(line)
        if len(self.log_lines) > 100:
            self.log_lines = self.log_lines[-50:]


class VisionGUI:
    def __init__(self):
        self.ai = AIVisionMouse()
        self.root = tk.Tk()
        self.root.title("AI Vision Mouse - Computer Vision")
        self.root.geometry("700x550")
        self.root.configure(bg="#1a1a2e")
        self.root.attributes('-topmost', True)

        title = tk.Label(self.root, text="AI VISION MOUSE", font=("Consolas", 18, "bold"),
                         fg="#00ff88", bg="#1a1a2e")
        title.pack(pady=5)

        btn_frame = tk.Frame(self.root, bg="#1a1a2e")
        btn_frame.pack(pady=5)

        self.btn_style = {"font": ("Consolas", 10, "bold"), "fg": "white", "width": 18, "height": 1,
                          "relief": "flat", "cursor": "hand2"}

        tk.Button(btn_frame, text="ANALIZZA SCHERMO", bg="#0f3460", command=self.cmd_analizza,
                  **self.btn_style).grid(row=0, column=0, padx=3, pady=2)
        tk.Button(btn_frame, text="TROVA PULSANTI", bg="#533483", command=self.cmd_pulsanti,
                  **self.btn_style).grid(row=0, column=1, padx=3, pady=2)
        tk.Button(btn_frame, text="RILEVA MOVIMENTO", bg="#e94560", command=self.cmd_movimento,
                  **self.btn_style).grid(row=1, column=0, padx=3, pady=2)
        tk.Button(btn_frame, text="CERCA COLORE", bg="#16213e", command=self.cmd_colore,
                  **self.btn_style).grid(row=1, column=1, padx=3, pady=2)
        tk.Button(btn_frame, text="MOUSE AI AUTO", bg="#00b4d8", command=self.cmd_auto,
                  **self.btn_style).grid(row=2, column=0, padx=3, pady=2)
        tk.Button(btn_frame, text="STOP", bg="#c0392b", command=self.cmd_stop,
                  **self.btn_style).grid(row=2, column=1, padx=3, pady=2)

        color_frame = tk.Frame(self.root, bg="#1a1a2e")
        color_frame.pack(pady=2)
        tk.Label(color_frame, text="Colore:", fg="white", bg="#1a1a2e",
                 font=("Consolas", 10)).pack(side=tk.LEFT)
        self.color_var = tk.StringVar(value="rosso")
        for c in ["rosso", "verde", "blu", "giallo"]:
            tk.Radiobutton(color_frame, text=c, variable=self.color_var, value=c,
                           fg="white", bg="#1a1a2e", selectcolor="#333",
                           font=("Consolas", 9)).pack(side=tk.LEFT, padx=3)

        self.console = tk.Text(self.root, height=18, bg="#0d1117", fg="#00ff88",
                               font=("Consolas", 9), insertbackground="#00ff88",
                               relief="flat", borderwidth=0)
        self.console.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        self.console.insert(tk.END, ">> AI Vision Mouse pronto. Scegli un'azione.\n")

        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def print_console(self, text):
        self.console.insert(tk.END, text + "\n")
        self.console.see(tk.END)
        self.ai.log(text)

    def cmd_analizza(self):
        self.print_console("\n--- ANALISI SCHERMO ---")
        self.root.iconify()
        time.sleep(0.3)
        frame = self.ai.screenshot_to_cv()
        self.root.deiconify()
        info = self.ai.analizza_schermo(frame)
        for k, v in info.items():
            self.print_console(f"  {k}: {v}")
        self.print_console("Analisi completata.")

    def cmd_pulsanti(self):
        self.print_console("\n--- RICERCA PULSANTI ---")
        self.root.iconify()
        time.sleep(0.3)
        frame = self.ai.screenshot_to_cv()
        self.root.deiconify()
        buttons = self.ai.trova_pulsanti(frame)
        if buttons:
            self.print_console(f"  Trovati {len(buttons)} elementi UI:")
            for i, b in enumerate(buttons[:10]):
                self.print_console(f"    [{i+1}] pos=({b['x']},{b['y']}) dim={b['w']}x{b['h']}px")
            self.ai.detected_elements = buttons
            self.print_console("  Clicca 'MOUSE AI AUTO' per navigarli.")
        else:
            self.print_console("  Nessun pulsante rilevato.")

    def cmd_movimento(self):
        self.print_console("\n--- RILEVAMENTO MOVIMENTO (3 sec) ---")
        self.ai.running = True
        self.ai.last_frame = None
        threading.Thread(target=self._loop_movimento, daemon=True).start()

    def _loop_movimento(self):
        start = time.time()
        while self.ai.running and time.time() - start < 3:
            frame = self.ai.screenshot_to_cv()
            movs = self.ai.rileva_movimento(frame)
            if movs:
                for m in movs[:3]:
                    self.root.after(0, self.print_console,
                                   f"  Movimento a ({m['x']},{m['y']}) area={m['area']}px")
            time.sleep(0.5)
        self.root.after(0, self.print_console, "Rilevamento movimento terminato.")
        self.ai.running = False

    def cmd_colore(self):
        colore = self.color_var.get()
        self.print_console(f"\n--- RICERCA COLORE: {colore.upper()} ---")
        self.root.iconify()
        time.sleep(0.3)
        frame = self.ai.screenshot_to_cv()
        self.root.deiconify()
        aree = self.ai.trova_aree_colore(frame, colore)
        if aree:
            self.print_console(f"  Trovate {len(aree)} aree {colore}:")
            for i, a in enumerate(aree[:8]):
                self.print_console(f"    [{i+1}] centro=({a['x']},{a['y']}) dim={a['w']}x{a['h']}px")
            self.ai.detected_elements = aree
        else:
            self.print_console(f"  Nessuna area {colore} trovata.")

    def cmd_auto(self):
        if not self.ai.detected_elements:
            self.print_console("\n  Nessun elemento rilevato. Prima usa 'TROVA PULSANTI' o 'CERCA COLORE'.")
            return
        self.print_console(f"\n--- MOUSE AI AUTO: navigo {len(self.ai.detected_elements)} elementi ---")
        self.ai.running = True
        threading.Thread(target=self._auto_navigate, daemon=True).start()

    def _auto_navigate(self):
        for i, el in enumerate(self.ai.detected_elements[:10]):
            if not self.ai.running:
                break
            x, y = el["x"], el["y"]
            self.root.after(0, self.print_console, f"  [{i+1}] Mouse -> ({x},{y})")
            self.ai.muovi_mouse_a(x, y, 0.4)
            time.sleep(0.8)
        self.root.after(0, self.print_console, "Navigazione completata.")
        self.ai.running = False

    def cmd_stop(self):
        self.ai.running = False
        self.print_console("\n  STOP - Operazioni fermate.")

    def on_close(self):
        self.ai.running = False
        self.root.destroy()

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    gui = VisionGUI()
    gui.run()
