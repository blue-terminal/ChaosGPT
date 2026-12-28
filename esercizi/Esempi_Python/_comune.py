# -*- coding: utf-8 -*-
"""
Helper comune a tutti gli esempi.

- Aggiunge la cartella del progetto al percorso di Python, così "import smart_chaos" funziona.
- Si sposta nella cartella del progetto, così i database e le cartelle creati
  dal programma (agent_memory.db, outputs/, reports/) finiscono lì e non sul desktop.
- Espone ex(): chiama una funzione, stampa il risultato, e salta le azioni fisiche
  (mouse, tastiera, audio, webcam) finché AZIONI_FISICHE resta False.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PROGETTO = r"C:\Users\NOME_UTENTE\Downloads\ChaosGPT-main\ChaosGPT-main"

# Metti True solo quando vuoi che gli esempi tocchino davvero mouse, tastiera, audio o webcam.
AZIONI_FISICHE = False

sys.path.insert(0, PROGETTO)
os.chdir(PROGETTO)

# File di prova usato da alcuni esempi (lettura, ricerca, apertura).
DEMO = os.path.join(HERE, "demo_testo.txt")
if not os.path.exists(DEMO):
    with open(DEMO, "w", encoding="utf-8") as f:
        f.write("Riga uno del file demo.\nRiga due: ciao dal libro.\n")


def ex(nome, fisica, fn, *args, **kwargs):
    """Chiama fn(*args, **kwargs) e stampa il risultato.

    fisica=True significa che la funzione muove mouse/tastiera, suona, usa la webcam
    o apre finestre: in quel caso viene saltata se AZIONI_FISICHE è False.
    """
    if fisica and not AZIONI_FISICHE:
        print(f"[saltato] {nome}: tocca mouse/tastiera/audio/finestre. "
              f"Metti AZIONI_FISICHE = True in _comune.py per eseguirlo.")
        return None
    try:
        risultato = fn(*args, **kwargs)
        print(f"{nome} -> {risultato}")
        return risultato
    except Exception as e:
        print(f"{nome} -> ERRORE: {e}")
        return None
