"""
SCRIPT 50 - Il modulo collections: Counter e defaultdict
Obiettivo: utilizzare strumenti della libreria standard per aggregare dati.
"""

from collections import Counter, defaultdict

eventi = [
    {"username": "admin", "ip": "192.168.1.20", "evento": "LOGIN_FAIL"},
    {"username": "mario", "ip": "192.168.1.10", "evento": "LOGIN_OK"},
    {"username": "admin", "ip": "192.168.1.20", "evento": "LOGIN_FAIL"},
    {"username": "lucia", "ip": "192.168.1.15", "evento": "LOGIN_OK"},
    {"username": "admin", "ip": "10.0.0.8", "evento": "LOGIN_FAIL"}
]

# Counter conta automaticamente le occorrenze.
conteggio_eventi = Counter(record["evento"] for record in eventi)
print("Conteggio eventi:", conteggio_eventi)
print("Eventi più frequenti:", conteggio_eventi.most_common())

# defaultdict(list) crea automaticamente una lista per una nuova chiave.
eventi_per_ip = defaultdict(list)

for record in eventi:
    eventi_per_ip[record["ip"]].append(record["evento"])

print("\nEventi raggruppati per IP:")
for ip, elenco_eventi in eventi_per_ip.items():
    print(ip, "->", elenco_eventi)

# defaultdict(int) inizializza a zero i nuovi contatori.
fallimenti_per_utente = defaultdict(int)

for record in eventi:
    if record["evento"] == "LOGIN_FAIL":
        fallimenti_per_utente[record["username"]] += 1

print("\nFallimenti per utente:")
for username, totale in fallimenti_per_utente.items():
    print(username, "->", totale)
