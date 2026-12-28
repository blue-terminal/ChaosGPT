"""
Test di smart_chaos.py in un solo file.

Testa solo le funzioni sicure: nessun movimento del mouse, nessuna tastiera,
nessuna webcam. Le funzioni vengono estratte dal file con ast, cosi' il
programma non parte durante il test.

Esegui con:  python test_smart_chaos.py
"""
import ast
import os
import sys
import importlib.util
import unittest
import requests
from colorama import Fore

SORGENTE = "smart_chaos.py"
NOMI = {"parse_voice_command", "web_request", "get_active_model",
        "_VOCE_BLOCCATE", "OLLAMA_MODEL", "OLLAMA_URL"}


def carica_funzioni():
    """Legge smart_chaos.py e restituisce solo le funzioni e variabili che servono."""
    with open(SORGENTE, encoding="utf-8") as f:
        albero = ast.parse(f.read())
    corpo = []
    for nodo in albero.body:
        if isinstance(nodo, ast.FunctionDef) and nodo.name in NOMI:
            corpo.append(nodo)
        elif isinstance(nodo, ast.Assign) and any(getattr(t, "id", None) in NOMI for t in nodo.targets):
            corpo.append(nodo)
    spazio = {"requests": requests, "Fore": Fore,
              "terminal_log": lambda *a, **k: None,
              "OLLAMA_MODEL": "", "OLLAMA_URL": ""}
    exec(compile(ast.Module(body=corpo, type_ignores=[]), SORGENTE, "exec"), spazio)
    return spazio


F = carica_funzioni()


class TestComandiVocali(unittest.TestCase):
    """parse_voice_command: solo comandi consentiti, di sistema bloccati."""

    def test_apri_app(self):
        self.assertEqual(F["parse_voice_command"]("apri notepad"),
                         {"cmd": "open_app", "app_name": "notepad"})

    def test_cerca(self):
        self.assertEqual(F["parse_voice_command"]("cerca gatti"),
                         {"cmd": "search_and_learn", "topic": "gatti"})

    def test_scrivi(self):
        self.assertEqual(F["parse_voice_command"]("scrivi ciao mondo")["cmd"], "keyboard_write")

    def test_leggi_schermo(self):
        self.assertEqual(F["parse_voice_command"]("leggi schermo"), {"cmd": "read_screen"})

    def test_spegni_bloccato(self):
        self.assertIsNone(F["parse_voice_command"]("spegni il pc"))

    def test_powershell_bloccato(self):
        self.assertIsNone(F["parse_voice_command"]("apri powershell"))

    def test_frase_neutra_ignorata(self):
        self.assertIsNone(F["parse_voice_command"]("ciao a tutti"))


class TestRichiestaWeb(unittest.TestCase):
    """web_request: solo http/https, nessun invio di dati."""

    def test_url_non_valido(self):
        self.assertTrue(F["web_request"]("ftp://esempio").startswith("Errore"))

    def test_example_com(self):
        self.assertTrue(F["web_request"]("https://example.com").startswith("HTTP 200"))


class TestModello(unittest.TestCase):
    """get_active_model: usa il modello scelto, senza ripiego su altri."""

    def test_modello_scelto(self):
        F["OLLAMA_MODEL"] = "huihui_ai/dolphin3-abliterated:8b"
        F["OLLAMA_URL"] = "http://localhost:11434/api/generate"
        self.assertEqual(F["get_active_model"](), "huihui_ai/dolphin3-abliterated:8b")


class _OrologioFinto:
    def __init__(self):
        self.t = 0.0

    def monotonic(self):
        return self.t

    def sleep(self, secondi):
        self.t += secondi

    def strftime(self, formato):
        return ""


@unittest.skipUnless(os.name == "nt", "solo Windows")
class TestGamingWarpips(unittest.TestCase):
    """gaming_warpips.py: nessun clic vero, gli eventi vengono solo registrati."""

    AREA = (100, 50, 1000, 600)

    def setUp(self):
        spec = importlib.util.spec_from_file_location("gaming_warpips", "gaming_warpips.py")
        self.g = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.g)
        self.spostamenti, self.clic = [], []
        self.g.invia = lambda evento: self.clic.append(evento.mi.dwFlags)
        self.g.sposta = lambda x, y: self.spostamenti.append((x, y))
        self.g.area_gioco = lambda: self.AREA
        self.g.nuovo = lambda tasto: False
        self.g.scrivi = lambda testo: None
        self.g.time = _OrologioFinto()
        self.posizioni = {"truppe": [[0.1, 0.9], [0.2, 0.9]], "abilita": [[0.8, 0.9]],
                          "bersaglio": [0.5, 0.5]}
        self.memoria = {"pesi": [1.0, 1.0], "vittorie": 0, "sconfitte": 0}
        self.battaglia = {"piano": [1.0, 1.0], "clic": [0, 0]}

    def giro(self):
        self.g.giro(self.posizioni, self.memoria, self.battaglia)

    def test_parte_fermo_e_da_fermo_non_clicca(self):
        self.assertFalse(self.g.stato["attivo"])
        with self.assertRaises(self.g.Interrotto):
            self.giro()
        self.assertEqual(self.clic, [])

    def test_fuori_da_warpips_non_clicca(self):
        self.g.stato["attivo"] = True
        self.g.area_gioco = lambda: None
        with self.assertRaises(self.g.Interrotto):
            self.giro()
        self.assertEqual((self.clic, self.spostamenti), ([], []))

    def test_clicca_le_carte_e_il_bersaglio(self):
        self.g.stato["attivo"] = True
        self.giro()
        self.assertTrue(set(self.spostamenti[:2]) <= {(200, 590), (300, 590)})
        self.assertEqual(self.spostamenti[2:], [(900, 590), (600, 350)])
        self.assertEqual(sum(self.battaglia["clic"]), 2)
        self.assertEqual(self.clic, [self.g.MOUSEEVENTF_LEFTDOWN, self.g.MOUSEEVENTF_LEFTUP] * 4)

    def test_cambio_finestra_durante_un_clic_rilascia_il_mouse(self):
        self.g.stato["attivo"] = True
        self.g.area_gioco = lambda: None if self.clic else self.AREA
        with self.assertRaises(self.g.Interrotto):
            self.giro()
        self.assertEqual(self.clic, [self.g.MOUSEEVENTF_LEFTDOWN, self.g.MOUSEEVENTF_LEFTUP])

    def test_vittoria_premia_e_sconfitta_penalizza_la_carta_piu_usata(self):
        for vinto, confronto in ((True, self.assertGreater), (False, self.assertLess)):
            memoria = {"pesi": [1.0, 1.0], "vittorie": 0, "sconfitte": 0}
            self.assertTrue(self.g.impara_esito(memoria, {"clic": [9, 1]}, vinto))
            confronto(memoria["pesi"][0], memoria["pesi"][1])
        self.assertFalse(self.g.impara_esito(self.memoria, {"clic": [0, 0]}, True))
        self.assertEqual(self.memoria["pesi"], [1.0, 1.0])

    def test_tasti_insegnati_premuti_e_rilasciati(self):
        eventi = []
        self.g.user32 = type("U", (), {"keybd_event": lambda s, vk, sc, flag, x: eventi.append((vk, flag & 2)),
                                       "MapVirtualKeyW": lambda s, vk, m: 0})()
        self.g.stato["attivo"] = True
        self.posizioni = {"truppe": [], "abilita": [], "bersaglio": None, "tasti": [32, 68]}
        self.memoria["pesi"], self.battaglia = [], {"piano": [], "clic": []}
        self.giro()
        self.assertEqual(eventi, [(32, 0), (32, 2), (68, 0), (68, 2)])

    def test_f3_durante_il_gioco_ferma_i_clic(self):
        self.g.stato["attivo"] = True
        self.g.nuovo = lambda tasto: tasto == "perso"
        with self.assertRaises(self.g.Interrotto):
            self.giro()
        self.assertIs(self.g.stato["esito"], False)
        self.assertEqual(self.clic, [])

class TestCollegamentoWarpips(unittest.TestCase):
    """avvia_gioco_warpips: apre il giocatore una volta sola."""

    def carica(self, processi):
        avviati = []
        falso = type("Finto", (), {})
        psutil, subprocess = falso(), falso()
        psutil.process_iter = lambda campi: [type("P", (), {"info": {"cmdline": c}})() for c in processi]
        subprocess.Popen = lambda *a, **k: avviati.append(a[0])
        subprocess.CREATE_NEW_CONSOLE = 16
        spazio = {"os": os, "sys": sys, "psutil": psutil, "subprocess": subprocess, "__file__": SORGENTE}
        with open(SORGENTE, encoding="utf-8") as f:
            albero = ast.parse(f.read())
        corpo = [n for n in albero.body
                 if isinstance(n, ast.FunctionDef) and n.name == "avvia_gioco_warpips"]
        exec(compile(ast.Module(body=corpo, type_ignores=[]), SORGENTE, "exec"), spazio)
        return spazio["avvia_gioco_warpips"], avviati

    def test_avvia_se_chiuso(self):
        avvia, avviati = self.carica([["python", "altro.py"], None])
        self.assertTrue(avvia())
        self.assertTrue(avviati[0][1].endswith("gaming_warpips.py"))

    def test_non_apre_due_copie(self):
        avvia, avviati = self.carica([["python", "gaming_warpips.py"]])
        self.assertFalse(avvia())
        self.assertEqual(avviati, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
