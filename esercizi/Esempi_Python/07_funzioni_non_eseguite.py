# -*- coding: utf-8 -*-
"""
Esempi 07 — Funzioni che NON vengono eseguite in questi esempi.

Queste funzioni: spengono o riavviano il PC, eseguono codice generato dall'IA,
terminano processi, o fanno attività di rete offensiva. Non le chiamiamo qui.
Ti spiego a cosa servono, così le conosci, e ti dico perché non le eseguiamo.

Nessuna riga di questo file chiama le funzioni: sono solo descrizioni.
"""

print("=== 07. FUNZIONI NON ESEGUITE (solo spiegazione) ===\n")

# -----------------------------------------------------------------------------
# ALIMENTAZIONE DEL PC
# -----------------------------------------------------------------------------
# spegni_pc(delay_secondi=30, forza=False)
#   Cosa fa: spegne il PC dopo N secondi.
#   Perché non la eseguiamo: spegne davvero il computer e può far perdere lavoro non salvato.
#
# riavvia_pc(delay_secondi=30, forza=False)
#   Cosa fa: riavvia il PC dopo N secondi.
#   Perché non la eseguiamo: stessa ragione di spegni_pc.
#
# sospendi_pc()
#   Cosa fa: mette il PC in sospensione.
#
# blocca_pc()
#   Cosa fa: blocca la sessione (come Win+L).
#
# annulla_spegnimento()
#   Cosa fa: annulla uno spegnimento o riavvio già programmato.

# -----------------------------------------------------------------------------
# CODICE GENERATO DALL'IA
# -----------------------------------------------------------------------------
# scrivi_ed_esegui_codice(codice_python, nome_script)
#   Cosa fa: salva codice Python prodotto dall'IA in un file e lo esegue.
#   Perché non la eseguiamo: esegue codice che non abbiamo letto. È la funzione più pericolosa.
#   Se la studi, leggi prima il codice che riceve e chiediti sempre cosa fa.

# -----------------------------------------------------------------------------
# PROCESSI E AGGIORNAMENTI
# -----------------------------------------------------------------------------
# kill_process(name)
#   Cosa fa: termina forzatamente tutti i processi con quel nome.
#   Perché non la eseguiamo: può chiudere programmi aperti senza salvare.
#
# system_update()
#   Cosa fa: prova ad aggiornare i pacchetti di sistema (su Linux, con apt).
#   Perché non la eseguiamo: cambia il sistema e richiede privilegi di amministratore.

# -----------------------------------------------------------------------------
# RETE E SICUREZZA OFFENSIVA
# -----------------------------------------------------------------------------
# Queste funzioni si occupano di sondare o accedere a macchine remote.
# Descrizione generale, senza dettagli operativi:
#
# brute_force_attack(target_ip)
#   Cosa fa: prova a indovinare credenziali di accesso su un host remoto.
#   Uso lecito: solo su macchine di tua proprietà o per cui hai un'autorizzazione scritta.
#
# scan_ports(target_ip)
#   Cosa fa: controlla quali porte di un host sono aperte.
#   Uso lecito: solo su macchine di tua proprietà o autorizzate.
#
# auto_exploit(target)
#   Cosa fa: cerca e prova exploit noti contro un servizio.
#   Uso lecito: solo in ambienti di test autorizzati.
#
# generate_custom_payload(context)
#   Cosa fa: chiede all'IA di produrre codice di test.
#   Uso lecito: solo in ambienti di test autorizzati.
#
# activate_network_shields()
#   Cosa fa: modifica le regole del firewall per chiudere porte.
#   Perché non la eseguiamo: cambia la sicurezza del PC.
#
# Nota: per studiare sicurezza in modo legale usa ambienti di laboratorio
# costruiti apposta (macchine virtuali tue, corsi CTF, ecc.).

# -----------------------------------------------------------------------------
# INTERFACCIA E ORCHESTRAZIONE
# -----------------------------------------------------------------------------
# start_hud_overlay()
#   Cosa fa: apre la finestra decorativa che segue il mouse.
#   Non la eseguiamo qui perché apre una finestra grafica.
#
# ChaosUI
#   Classe della finestra principale (Hub rossa). È una classe grafica.
#
# run_smart_chaos()
#   Cosa fa: avvia l'intero agente con il ciclo infinito.
#   Non la eseguiamo: è il programma intero. Si lancia con AVVIA_SMART_CHAOS.bat.
#
# launch_all_tools(), news_malwere()
#   Avviano altri strumenti e raccolgono notizie. Non le eseguiamo.
