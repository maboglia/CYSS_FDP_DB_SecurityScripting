# SCRIPT 24 - Dizionari: coppie chiave/valore
utente = {
    "username": "mrossi",
    "ruolo": "analista",
    "attivo": True
}

print("Username:", utente["username"])
utente["ultimo_accesso"] = "2026-11-29"

for chiave, valore in utente.items():
    print(f"{chiave}: {valore}")

# get() evita KeyError se la chiave non è presente.
print("Reparto:", utente.get("reparto", "non specificato"))
