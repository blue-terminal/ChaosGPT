"""
Versione gaming per Warpips: schiera le truppe da solo.

Warpips si gioca col mouse, sulle carte in basso. Gli insegni una volta dove sono
le carte, poi le clicca a rotazione: una carta in ricarica o troppo cara
semplicemente non risponde.

Tasti (con Warpips in primo piano):
  F7   memorizza la carta truppa che hai sotto il mouse
  F6   memorizza la carta abilita' (es. attacco aereo) sotto il mouse
  F9   memorizza il punto del campo dove lanciare le abilita'
  F4   poi un tasto: memorizza un tasto del gioco da premere per andare avanti
  F10  cancella tutte le posizioni
  F8   parte / si ferma (all'avvio e' sempre fermo)
  F2   la battaglia e' VINTA: il programma impara e si ferma
  F3   la battaglia e' PERSA: il programma impara e si ferma
Chiudi la finestra del terminale, o premi Ctrl+C li', per uscire.

Impara cosi': a ogni battaglia insiste un po' piu' su alcune carte, scelte a caso.
Se vinci, le carte usate di piu' verranno scelte piu' spesso; se perdi, meno.

Clicca SOLO se Warpips e' in primo piano, e solo dentro la sua finestra.
Se cambi finestra si ferma. Non usa il modello di Ollama.
"""
import argparse
import atexit
import ctypes
import json
import os
import random
import subprocess
import time
from ctypes import wintypes

GIOCO_EXE = os.path.expandvars(r"%USERPROFILE%\Epic Games\Warpips\Warpips.exe")
PROCESSO_GIOCO = "warpips.exe"
FILE_POSIZIONI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "warpips_posizioni.json")
FILE_APPRENDIMENTO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "warpips_apprendimento.json")
PAUSA_TRA_CARTE = (0.25, 0.6)  # secondi: aumentala se vuoi che clicchi piu' piano

VK = {"tasto": 0x73, "vinto": 0x71, "perso": 0x72, "abilita": 0x75, "truppa": 0x76, "avvia": 0x77, "bersaglio": 0x78, "cancella": 0x79}
MOUSEEVENTF_LEFTDOWN = 0x0002
MOUSEEVENTF_LEFTUP = 0x0004


class MOUSEINPUT(ctypes.Structure):
    _fields_ = [("dx", wintypes.LONG), ("dy", wintypes.LONG), ("mouseData", wintypes.DWORD),
                ("dwFlags", wintypes.DWORD), ("time", wintypes.DWORD), ("dwExtraInfo", ctypes.c_size_t)]


class INPUT(ctypes.Structure):
    _fields_ = [("type", wintypes.DWORD), ("mi", MOUSEINPUT)]


user32 = ctypes.WinDLL("user32", use_last_error=True)
kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
user32.SendInput.argtypes = (wintypes.UINT, ctypes.POINTER(INPUT), ctypes.c_int)
user32.GetForegroundWindow.restype = wintypes.HWND
user32.GetWindowThreadProcessId.argtypes = (wintypes.HWND, ctypes.POINTER(wintypes.DWORD))
user32.GetClientRect.argtypes = (wintypes.HWND, ctypes.POINTER(wintypes.RECT))
user32.ClientToScreen.argtypes = (wintypes.HWND, ctypes.POINTER(wintypes.POINT))
user32.GetCursorPos.argtypes = (ctypes.POINTER(wintypes.POINT),)
user32.SetCursorPos.argtypes = (ctypes.c_int, ctypes.c_int)
user32.GetAsyncKeyState.restype = ctypes.c_short
kernel32.OpenProcess.argtypes = (wintypes.DWORD, wintypes.BOOL, wintypes.DWORD)
kernel32.OpenProcess.restype = wintypes.HANDLE
kernel32.QueryFullProcessImageNameW.argtypes = (wintypes.HANDLE, wintypes.DWORD,
                                                wintypes.LPWSTR, ctypes.POINTER(wintypes.DWORD))
kernel32.CloseHandle.argtypes = (wintypes.HANDLE,)

stato = {"attivo": False, "mouse_giu": False, "log": None, "esito": None,
         "tasto_giu": None, "attesa_tasto": False}
tasti_prima = {}


class Interrotto(Exception):
    """Warpips non e' piu' in primo piano, oppure e' stato premuto F8."""


def scrivi(testo):
    riga = f"[{time.strftime('%H:%M:%S')}] {testo}"
    print(riga, flush=True)
    if stato["log"]:
        with open(stato["log"], "a", encoding="utf-8") as f:
            f.write(riga + "\n")


# --- finestra, mouse e tasti ---
def nome_processo(finestra):
    pid = wintypes.DWORD()
    user32.GetWindowThreadProcessId(finestra, ctypes.byref(pid))
    processo = kernel32.OpenProcess(0x1000, False, pid.value)  # solo lettura delle informazioni
    if not processo:
        return ""
    try:
        nome = ctypes.create_unicode_buffer(1024)
        lunghezza = wintypes.DWORD(1024)
        if kernel32.QueryFullProcessImageNameW(processo, 0, nome, ctypes.byref(lunghezza)):
            return os.path.basename(nome.value).lower()
        return ""
    finally:
        kernel32.CloseHandle(processo)


def area_gioco():
    """(x, y, larghezza, altezza) della finestra di Warpips, se e' in primo piano."""
    finestra = user32.GetForegroundWindow()
    if not finestra or nome_processo(finestra) != PROCESSO_GIOCO:
        return None
    rettangolo, origine = wintypes.RECT(), wintypes.POINT(0, 0)
    if not user32.GetClientRect(finestra, ctypes.byref(rettangolo)):
        return None
    if not user32.ClientToScreen(finestra, ctypes.byref(origine)):
        return None
    if rettangolo.right <= 0 or rettangolo.bottom <= 0:
        return None
    return origine.x, origine.y, rettangolo.right, rettangolo.bottom


def cursore_nella(area):
    """Posizione del mouse come frazione della finestra, o None se e' fuori."""
    punto = wintypes.POINT()
    user32.GetCursorPos(ctypes.byref(punto))
    x, y, larghezza, altezza = area
    fx, fy = (punto.x - x) / larghezza, (punto.y - y) / altezza
    return (round(fx, 4), round(fy, 4)) if 0 <= fx < 1 and 0 <= fy < 1 else None


def sposta(x, y):
    user32.SetCursorPos(x, y)


def invia(evento):
    user32.SendInput(1, ctypes.byref(evento), ctypes.sizeof(INPUT))


def _bottone(flag):
    invia(INPUT(type=0, mi=MOUSEINPUT(0, 0, 0, flag, 0, 0)))
    stato["mouse_giu"] = flag == MOUSEEVENTF_LEFTDOWN


def rilascia_mouse():
    """Rilascia il mouse e l'eventuale tasto rimasto premuto."""
    if stato["tasto_giu"] is not None:
        _tastiera(stato["tasto_giu"], True)
    if stato["mouse_giu"]:
        _bottone(MOUSEEVENTF_LEFTUP)


def _tastiera(vk, rilascio):
    flag = (0x0002 if rilascio else 0) | (0x0001 if 0x25 <= vk <= 0x28 else 0)  # frecce: tasti estesi
    user32.keybd_event(vk, user32.MapVirtualKeyW(vk, 0), flag, 0)
    stato["tasto_giu"] = None if rilascio else vk


def premuto(vk):
    return bool(user32.GetAsyncKeyState(vk) & 0x8000)


def premi_tasto(vk):
    if area_gioco() is None or not stato["attivo"]:
        raise Interrotto
    try:
        _tastiera(vk, False)
        aspetta(0.08)
    finally:
        _tastiera(vk, True)


def nuovo(tasto):
    """True una sola volta per ogni pressione del tasto."""
    giu = bool(user32.GetAsyncKeyState(VK[tasto]) & 0x8000)
    scatto = giu and not tasti_prima.get(tasto, False)
    tasti_prima[tasto] = giu
    return scatto


def controlla_tasti():
    """F8 parte/ferma; F2 e F3 segnano l'esito della battaglia e fermano."""
    if nuovo("avvia") and area_gioco():
        stato["attivo"] = not stato["attivo"]
        scrivi("PARTITO (F8 per fermare)" if stato["attivo"] else "Fermo (F8 per ripartire)")
    for tasto, vinto in (("vinto", True), ("perso", False)):
        if nuovo(tasto) and area_gioco():
            stato["esito"] = vinto
            stato["attivo"] = False


def aspetta(secondi):
    fine = time.monotonic() + secondi
    while True:
        controlla_tasti()
        if not stato["attivo"] or area_gioco() is None:
            raise Interrotto
        resta = fine - time.monotonic()
        if resta <= 0:
            return
        time.sleep(min(0.02, resta))


def clicca(punto):
    area = area_gioco()
    if area is None or not stato["attivo"]:
        raise Interrotto
    x, y, larghezza, altezza = area
    sposta(x + int(punto[0] * larghezza), y + int(punto[1] * altezza))
    aspetta(0.05)
    try:
        _bottone(MOUSEEVENTF_LEFTDOWN)
        aspetta(0.06)
    finally:
        rilascia_mouse()


# --- posizioni ---
def vuote():
    return {"truppe": [], "abilita": [], "bersaglio": None, "tasti": []}


def carica():
    try:
        with open(FILE_POSIZIONI, encoding="utf-8") as f:
            return {**vuote(), **json.load(f)}
    except (OSError, ValueError):
        return vuote()


def salva(posizioni):
    with open(FILE_POSIZIONI, "w", encoding="utf-8") as f:
        json.dump(posizioni, f, indent=2)


def impara(posizioni):
    """Memorizza la posizione del mouse quando premi F6, F7, F9; F10 cancella tutto."""
    if stato["attesa_tasto"] and area_gioco():
        # Invio, Tab, spazio, frecce, lettere e numeri. Esc escluso: apre il menu di pausa.
        for vk in (0x09, 0x0D, 0x20, *range(0x25, 0x29), *range(0x30, 0x3A), *range(0x41, 0x5B)):
            if premuto(vk):
                stato["attesa_tasto"] = False
                if vk not in posizioni["tasti"]:
                    posizioni["tasti"].append(vk)
                    salva(posizioni)
                scrivi(f"Memorizzato il tasto di gioco (codice {vk})")
                break
    if nuovo("tasto") and area_gioco():
        stato["attesa_tasto"] = True
        scrivi("Ora premi il tasto del gioco da usare")
    for tasto in ("truppa", "abilita", "bersaglio", "cancella"):
        if not nuovo(tasto):
            continue
        area = area_gioco()
        if area is None:
            continue
        if tasto == "cancella":
            posizioni.update(vuote())
            scrivi("Posizioni cancellate")
        else:
            punto = cursore_nella(area)
            if punto is None:
                scrivi("Metti il mouse dentro la finestra di Warpips")
                continue
            if tasto == "bersaglio":
                posizioni["bersaglio"] = list(punto)
                scrivi("Memorizzato il bersaglio delle abilita'")
            else:
                elenco = posizioni["truppe" if tasto == "truppa" else "abilita"]
                elenco.append(list(punto))
                scrivi(f"Memorizzata carta {tasto} numero {len(elenco)}")
        salva(posizioni)


# --- apprendimento ---
def carica_apprendimento():
    base = {"pesi": [], "vittorie": 0, "sconfitte": 0}
    try:
        with open(FILE_APPRENDIMENTO, encoding="utf-8") as f:
            return {**base, **json.load(f)}
    except (OSError, ValueError):
        return base


def salva_apprendimento(memoria):
    with open(FILE_APPRENDIMENTO, "w", encoding="utf-8") as f:
        json.dump(memoria, f, indent=2)


def nuova_battaglia(memoria, numero_carte):
    """Un 'piano' a caso per provare cose diverse, e il conteggio dei clic per carta."""
    memoria["pesi"] = (memoria["pesi"] + [1.0] * numero_carte)[:numero_carte]
    return {"piano": [random.uniform(0.5, 2.0) for _ in range(numero_carte)],
            "clic": [0] * numero_carte}


def impara_esito(memoria, battaglia, vinto):
    """Vittoria: le carte usate piu' della media salgono. Sconfitta: scendono."""
    totale = sum(battaglia["clic"])
    if not totale:
        return False
    media = 1 / len(battaglia["clic"])
    segno = 1 if vinto else -1
    for i, clic in enumerate(battaglia["clic"]):
        peso = memoria["pesi"][i] * (1 + segno * (clic / totale - media))
        memoria["pesi"][i] = round(min(5.0, max(0.2, peso)), 3)
    memoria["vittorie" if vinto else "sconfitte"] += 1
    return True


# --- gioco ---
def giro(posizioni, memoria, battaglia):
    """Schiera tante carte quante sono le truppe, scegliendo di piu' quelle col peso alto."""
    truppe = posizioni["truppe"]
    for _ in truppe:
        pesi = [p * q for p, q in zip(memoria["pesi"], battaglia["piano"])]
        i = random.choices(range(len(truppe)), weights=pesi)[0]
        clicca(truppe[i])
        battaglia["clic"][i] += 1
        aspetta(random.uniform(*PAUSA_TRA_CARTE))
    if posizioni["bersaglio"]:
        for punto in posizioni["abilita"]:
            clicca(punto)
            aspetta(0.15)
            clicca(posizioni["bersaglio"])
            aspetta(random.uniform(*PAUSA_TRA_CARTE))
    for vk in posizioni.get("tasti", []):
        premi_tasto(vk)
        aspetta(random.uniform(*PAUSA_TRA_CARTE))


def gioco_aperto():
    elenco = subprocess.run(["tasklist", "/FI", "IMAGENAME eq Warpips.exe"],
                            capture_output=True, text=True, errors="ignore").stdout
    return "warpips" in elenco.lower()


def main():
    argomenti = argparse.ArgumentParser(description="Gioca a Warpips schierando le truppe")
    argomenti.add_argument("--log", help="file in cui copiare i messaggi")
    stato["log"] = argomenti.parse_args().log

    user32.SetProcessDPIAware()  # coordinate vere anche con lo zoom di Windows
    atexit.register(rilascia_mouse)
    tipo_gestore = ctypes.WINFUNCTYPE(wintypes.BOOL, wintypes.DWORD)
    gestore = tipo_gestore(lambda evento: rilascia_mouse() or False)
    kernel32.SetConsoleCtrlHandler(gestore, True)

    if not gioco_aperto():
        if os.path.exists(GIOCO_EXE):
            scrivi("Apro Warpips...")
            os.startfile(GIOCO_EXE)
        else:
            scrivi(f"Warpips non trovato in {GIOCO_EXE}: aprilo a mano.")
    posizioni = carica()
    memoria = carica_apprendimento()
    battaglia = nuova_battaglia(memoria, len(posizioni["truppe"]))
    scrivi(f"Carte memorizzate: {len(posizioni['truppe'])} truppe, {len(posizioni['abilita'])} abilita'")
    scrivi(f"Battaglie imparate: {memoria['vittorie']} vinte, {memoria['sconfitte']} perse")
    scrivi("In battaglia: mouse su ogni carta truppa + F7. Carte abilita' + F6, poi il bersaglio + F9.")
    scrivi("F8 = parte / si ferma. F2 = vinta, F3 = persa. F4 = insegna un tasto. F10 = cancella tutto.")
    scrivi("Chiudi questa finestra per uscire.")
    try:
        while True:
            controlla_tasti()
            if stato["esito"] is not None:
                if impara_esito(memoria, battaglia, stato["esito"]):
                    salva_apprendimento(memoria)
                    scrivi(f"Imparato. Pesi delle carte: {memoria['pesi']}")
                else:
                    scrivi("Nessuna truppa schierata in questa battaglia: non imparo nulla")
                battaglia = nuova_battaglia(memoria, len(posizioni["truppe"]))
                stato["esito"] = None
            if stato["attivo"]:
                if area_gioco() is None:
                    stato["attivo"] = False
                    scrivi("Fermo: Warpips non e' in primo piano. Torna al gioco e premi F8.")
                elif not (posizioni["truppe"] or (posizioni["abilita"] and posizioni["bersaglio"])
                          or posizioni["tasti"]):
                    stato["attivo"] = False
                    scrivi("Non ho carte memorizzate: mouse su una carta e premi F7.")
                else:
                    try:
                        giro(posizioni, memoria, battaglia)
                    except Interrotto:
                        pass
            else:
                quante = len(posizioni["truppe"])
                impara(posizioni)
                if len(posizioni["truppe"]) != quante:
                    if not posizioni["truppe"]:  # F10: si ricomincia anche a imparare
                        memoria.update(pesi=[], vittorie=0, sconfitte=0)
                        salva_apprendimento(memoria)
                    battaglia = nuova_battaglia(memoria, len(posizioni["truppe"]))
            time.sleep(0.05)
    except KeyboardInterrupt:
        scrivi("Chiuso.")
    finally:
        rilascia_mouse()


if __name__ == "__main__":
    main()
