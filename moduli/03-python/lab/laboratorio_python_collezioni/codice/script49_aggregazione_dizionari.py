"""
SCRIPT 49 - Aggregazione e conteggi con i dizionari
Obiettivo: costruire statistiche contando le occorrenze dei valori.
"""

eventi = [
    {"username": "admin", "ip": "192.168.1.20", "evento": "LOGIN_FAIL"},
    {"username": "mario", "ip": "192.168.1.10", "evento": "LOGIN_OK"},
    {"username": "admin", "ip": "192.168.1.20", "evento": "LOGIN_FAIL"},
    {"username": "lucia", "ip": "192.168.1.15", "evento": "LOGIN_OK"},
    {"username": "admin", "ip": "10.0.0.8", "evento": "LOGIN_FAIL"}
]

# Conteggio manuale: se la chiave non esiste ancora, parte da zero.
fallimenti_per_utente = {}

for record in eventi:
    if record["evento"] == "LOGIN_FAIL":
        username = record["username"]

        if username not in fallimenti_per_utente:
            fallimenti_per_utente[username] = 0

        fallimenti_per_utente[username] += 1

print("Tentativi falliti per utente:")
for username, totale in fallimenti_per_utente.items():
    print(f"{username}: {totale}")

# Individuazione dell'utente con il maggior numero di tentativi falliti.
if fallimenti_per_utente:
    utente_piu_fallimenti = max(
        fallimenti_per_utente,
        key=fallimenti_per_utente.get
    )
    print(
        f"Utente con più fallimenti: {utente_piu_fallimenti} "
        f"({fallimenti_per_utente[utente_piu_fallimenti]})"
    )
