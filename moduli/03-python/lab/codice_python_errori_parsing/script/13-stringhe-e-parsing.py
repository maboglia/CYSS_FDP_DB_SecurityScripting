"""
SCRIPT 13 - Ricerca e manipolazione delle stringhe
Obiettivo: pulire una riga di testo ed estrarne i campi.
"""

riga = "  2026-12-08 09:02:15 192.168.1.20 admin LOGIN_FAIL  "

# strip() rimuove gli spazi iniziali e finali.
riga_pulita = riga.strip()
print(f"Riga pulita: {riga_pulita}")

# split() divide la stringa in una lista di campi usando gli spazi.
campi = riga_pulita.split()
print(f"Campi: {campi}")

# Estrazione dei campi in base al formato della riga:
# data, ora, IP, username, evento.
if len(campi) == 5:
    data, ora, indirizzo_ip, username, evento = campi
    print(f"Data e ora: {data} {ora}")
    print(f"Indirizzo IP: {indirizzo_ip}")
    print(f"Utente: {username}")
    print(f"Evento: {evento}")

# replace() sostituisce una parte del testo.
riga_etichettata = riga_pulita.replace("LOGIN_FAIL", "ACCESSO_FALLITO")
print(riga_etichettata)

# Ricerca di parole e sottostringhe.
if "LOGIN_FAIL" in riga_pulita:
    print("È presente un tentativo di accesso fallito.")
