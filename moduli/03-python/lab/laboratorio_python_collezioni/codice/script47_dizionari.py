"""
SCRIPT 47 - Dizionari (dict): coppie chiave-valore
Obiettivo: rappresentare record e consultare dati tramite chiavi.
"""

# Il dizionario associa una chiave a un valore.
utente = {
    "username": "mario",
    "ip": "192.168.1.10",
    "tentativi_falliti": 2,
    "attivo": True
}

# Accesso tramite chiave.
print("Username:", utente["username"])

# get() permette di specificare un valore predefinito se la chiave manca.
print("Ruolo:", utente.get("ruolo", "non specificato"))

# Inserimento e aggiornamento.
utente["ruolo"] = "analyst"
utente["tentativi_falliti"] = utente["tentativi_falliti"] + 1

# Verifica della presenza di una chiave.
if "ip" in utente:
    print("Indirizzo IP registrato:", utente["ip"])

# Iterazione sulle chiavi e sui valori.
for chiave, valore in utente.items():
    print(f"{chiave}: {valore}")

# Rimozione sicura con pop() e valore predefinito.
ruolo_rimosso = utente.pop("ruolo", None)
print("Ruolo rimosso:", ruolo_rimosso)
print("Record aggiornato:", utente)
