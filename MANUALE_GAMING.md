# Manuale: gaming con Warpips (versione 5.4)

`gaming_warpips.py` schiera da solo le truppe in Warpips e impara dalle battaglie vinte e perse.

## Cosa fa e cosa non fa

- Clicca le carte truppa che gli hai insegnato, e le carte abilità sul punto che hai scelto.
- Clicca **solo** con Warpips in primo piano e dentro la sua finestra. Se cambi finestra, si ferma.
- Non usa il modello di Ollama.
- Non capisce da solo se hai vinto o perso: glielo dici tu con un tasto.
- Non sceglie missioni, non compra potenziamenti e non preme i pulsanti dei menu.

## Cosa serve

- Windows 10 o 11 e Python 3.10 o successivo. Non servono librerie da installare.
- Warpips. Il programma lo cerca in `%USERPROFILE%\Epic Games\Warpips\Warpips.exe`; se è altrove, aprilo a mano.

## Avvio

Doppio clic su `AVVIA_GIOCO_WARPIPS.bat`, oppure:

```powershell
python gaming_warpips.py
```

Puoi avviarlo anche da ChaosGPT: scrivi come obiettivo una frase che contiene `warpips`. ChaosGPT apre il giocatore e non fa altri clic suoi finché l'obiettivo resta quello.

Parte sempre **fermo**.

## Insegnare le carte (una volta sola)

1. Entra in una battaglia.
2. Metti il mouse sopra la prima carta truppa e premi **F7**. Ripeti per ogni carta truppa.
3. Se hai abilità (per esempio un attacco aereo): mouse sulla carta e **F6**.
4. Per le abilità, metti il mouse sul punto del campo dove lanciarle e premi **F9**. Senza questo punto le abilità non vengono usate.

Le posizioni sono salvate in `warpips_posizioni.json` e valgono anche se cambi la grandezza della finestra, purché il gioco mantenga le stesse proporzioni.

## Giocare

| Tasto | Cosa fa |
|---|---|
| **F4** | poi un tasto del gioco: il programma lo premerà per andare avanti (Esc escluso) |
| **F8** | parte / si ferma |
| **F2** | battaglia vinta: impara e si ferma |
| **F3** | battaglia persa: impara e si ferma |
| **F10** | cancella posizioni e apprendimento (usalo se cambi truppe) |

Premi **F2** o **F3** appena la battaglia finisce: così il programma non continua a cliccare sulla schermata dei risultati.

## Come impara

A ogni battaglia insiste un po' di più su alcune carte, scelte a caso. Con **F2** le carte usate più della media guadagnano peso, con **F3** lo perdono. I pesi vanno da 0,2 a 5 e sono salvati in `warpips_apprendimento.json`.

È una statistica semplice: servono diverse battaglie prima di notare una differenza, e conta i clic, non le truppe davvero schierate.

## Fermarlo

- **F8** nel gioco, oppure cambia finestra.
- Per uscire del tutto, chiudi la finestra del terminale.

## Problemi comuni

| Problema | Cosa fare |
|---|---|
| F7 non memorizza nulla | Warpips deve essere in primo piano, con il mouse dentro la finestra. |
| Clicca nel posto sbagliato | Premi F10 e insegna di nuovo le carte. |
| Non schiera niente | Controlla di aver memorizzato le carte e di aver premuto F8. |
| Il gioco non reagisce ai tasti o ai clic | Se Warpips è avviato come amministratore, avvia allo stesso modo anche il programma. |

## Modificarlo

In cima a `gaming_warpips.py`:

| Impostazione | A cosa serve |
|---|---|
| `PAUSA_TRA_CARTE` | secondi tra un clic e l'altro |
| `VK` | tasti di comando |
| `GIOCO_EXE`, `PROCESSO_GIOCO` | percorso e nome del gioco |

## Controllare e pubblicare una nuova versione

1. Prova le modifiche (non clicca davvero):

```powershell
python test_smart_chaos.py
```

2. Aggiungi solo i file che hai cambiato, per esempio:

```powershell
git add gaming_warpips.py MANUALE_GAMING.md
```

3. Salva e pubblica sul ramo `chaos_core`:

```powershell
git commit -m "Descrivi la modifica"
```

```powershell
git push origin HEAD:chaos_core
```

Prima del push controlla che nei file non ci siano nome utente, indirizzi IP o password.
