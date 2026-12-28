# Esercizio 5 — Scrivere una funzione che salva su file

## Obiettivo
Scrivere una funzione nuova che usa file, rispettando lo stile del progetto (stringhe di ritorno, log con `terminal_log`).

## Compito
Scrivi la funzione `salva_nota(testo)` vicino alle funzioni di file (sezione "FILE", riga ~2180). Deve:

1. Aprire (in modalità append, `"a"`) il file `note_chaos.txt` nella cartella del progetto.
2. Scrivere una riga con data e ora, poi il testo.
3. Ritornare una stringa di esito, per esempio `"Nota salvata"`.
4. Se c'è un errore, ritornare una stringa che contiene la parola `Errore`.

Non è richiesto collegarla a `singolo_operaio`. Se vuoi, come bonus, aggiungila come comando (`elif cmd == 'salva_nota': ...`) e registrala.

## Suggerimento
Ricorda il formato usato nel file: `datetime.datetime.now().strftime(...)`, `os.path.dirname(os.path.abspath(__file__))` per il percorso del progetto.

## Lista di controllo
- [ ] La funzione ha una docstring
- [ ] Usa `with open(...)` per chiudere il file
- [ ] Non sovrascrive il file (usa `"a"`, non `"w"`)
- [ ] Ritorna una stringa in tutti i casi, anche in caso di errore
