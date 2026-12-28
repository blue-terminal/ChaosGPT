"""
Test di smart_chaos.py in un solo file.

Testa solo le funzioni sicure: nessun movimento del mouse, nessuna tastiera,
nessuna webcam. Le funzioni vengono estratte dal file con ast, cosi' il
programma non parte durante il test.

Esegui con:  python test_smart_chaos.py
"""
import ast
import os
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


class TestConfermaScript(unittest.TestCase):
    """scrivi_ed_esegui_codice: senza un si' esplicito non scrive e non esegue nulla."""

    def test_no_non_scrive_e_non_esegue(self):
        spazio = {"os": os, "Fore": Fore, "terminal_log": lambda *a, **k: None,
                  "conferma_script": lambda codice, nome: False}
        with open(SORGENTE, encoding="utf-8") as f:
            albero = ast.parse(f.read())
        corpo = [n for n in albero.body
                 if isinstance(n, ast.FunctionDef) and n.name == "scrivi_ed_esegui_codice"]
        exec(compile(ast.Module(body=corpo, type_ignores=[]), SORGENTE, "exec"), spazio)
        risultato = spazio["scrivi_ed_esegui_codice"]("print(1)", "rifiutato_test.py")
        self.assertIn("rifiutato", risultato)
        self.assertFalse(os.path.exists(os.path.join("outputs", "rifiutato_test.py")))


if __name__ == "__main__":
    unittest.main(verbosity=2)
