"""
SCRIPT 48 - Collezioni annidate
Obiettivo: rappresentare dati strutturati usando liste e dizionari insieme.
"""

# Lista di dizionari: ogni dizionario rappresenta un evento.
eventi = [
    {
        "timestamp": "2026-12-08 09:00:12",
        "ip": "192.168.1.10",
        "username": "mario",
        "evento": "LOGIN_OK"
    },
    {
        "timestamp": "2026-12-08 09:02:15",
        "ip": "192.168.1.20",
        "username": "admin",
        "evento": "LOGIN_FAIL"
    },
    {
        "timestamp": "2026-12-08 09:02:30",
        "ip": "192.168.1.20",
        "username": "admin",
        "evento": "LOGIN_FAIL"
    }
]

# Accesso a un campo del secondo evento.
print("Utente del secondo evento:", eventi[1]["username"])

# Scansione di tutti gli eventi.
for evento in eventi:
    print(
        f"{evento['timestamp']} | "
        f"{evento['ip']} | "
        f"{evento['username']} | "
        f"{evento['evento']}"
    )

# Filtrare gli eventi falliti costruendo una nuova lista.
eventi_falliti = [
    evento
    for evento in eventi
    if evento["evento"] == "LOGIN_FAIL"
]

print("Numero di accessi falliti:", len(eventi_falliti))
for evento in eventi_falliti:
    print(evento)
