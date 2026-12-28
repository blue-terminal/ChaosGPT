# Statistiche di comportamento di ChaosGPT (da log reali)

Statistiche ricavate da `ragionamento.log` e `smart_chaos.log`. Nessun test è stato eseguito per produrle.

## Sintesi

| Voce | Valore |
|---|---|
| Turni registrati | 684 |
| Turni con azioni registrate | 615 |
| Errori di decisione IA (JSON non valido) | 2 |

## Azioni più usate

| Azione | Conteggio |
|---|---|
| `press` | 144 |
| `click` | 127 |
| `read_screen` | 101 |
| `scroll` | 83 |
| `search_and_learn` | 66 |
| `browse_and_read_page` | 58 |
| `open_app` | 48 |
| `open_vivaldi` | 36 |
| `vision_analyze` | 33 |
| `click_first_link` | 32 |
| `generate_report` | 28 |
| `game_drive` | 28 |
| `keyboard_write` | 20 |
| `write_center` | 19 |

## Obiettivi più frequenti

| Obiettivo (inizio) | Turni |
|---|---|
| Gioca a Farming Simulator 22 | 148 |
| Cerca su Google ricette italiane | 141 |
| Cerca su Google "ricetta pasta carbonara" | 120 |
| Gioca a Just Die Already | 49 |
| Cerca ricetta lasagne su Google | 48 |
| Cerca informazioni utili | 16 |
| Naviga e leggi pagine web | 15 |
| Esplora il web e impara | 15 |

## Note

- Il conteggio "azioni per tipo" nasce da una riga per turno (`Azioni: ...`). 36 voci compaiono come `?`, cioè senza nome leggibile.
- Gli errori IA sono quelli registrati in `smart_chaos.log`. Possono essere sottostimati se il log è stato ripulito in passato.
- Le statistiche valgono per i log presenti nel repository, non per una misura controllata.
