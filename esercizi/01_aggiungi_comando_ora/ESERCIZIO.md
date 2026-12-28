# Esercizio 1 — Aggiungere un comando: `ora_corrente`

## Obiettivo
Aggiungere un nuovo comando che l'IA può usare, seguendo i 5 passi della guida (§6).

## Compito
1. Scrivi la funzione `ora_corrente()` che restituisce l'ora attuale come stringa (es. `"Ora attuale: 14:05:09"`). Mettila vicino a `get_system_info`.
2. Collegala in `singolo_operaio`: aggiungi `elif cmd == 'ora_corrente': res = ora_corrente()` nella catena `if/elif`.
3. Registrala con `agent_tools.register("ora_corrente", "...", {})`.
4. Aggiungi una frase in `ai_goals` in `ai_decision`.
5. Aggiungi `'ora_corrente': "Controllo l'ora"` nel dizionario `announcements` (facoltativo).

## Lista di controllo
- [ ] La funzione ritorna una stringa e non stampa solo a schermo
- [ ] Il nome in `elif cmd ==` è identico a quello della funzione chiamata
- [ ] Il file si salva e Python lo carica senza errori di sintassi (controlla con `python -m py_compile smart_chaos.py`)
- [ ] La frase in `ai_goals` è dentro la lista, con la virgola finale

## Suggerimento
Se vuoi provare la funzione da sola, senza IA, scrivi in un altro file:
```python
import importlib.util
```
e ragiona su come importare il modulo. Oppure chiedi al tuo modello di scrivere un piccolo test.
