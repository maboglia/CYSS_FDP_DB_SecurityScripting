"""
SCRIPT 14 - Introduzione alle espressioni regolari (re)
Obiettivo: individuare pattern, indirizzi IPv4 e codici evento nel testo.
"""

import re

testo = """
2026-12-08 09:02:15 192.168.1.20 admin LOGIN_FAIL
2026-12-08 09:05:10 10.0.0.15 lucia LOGIN_OK
Evento E104: autenticazione rifiutata
"""

# Pattern didattico per un IPv4: verifica la forma a quattro gruppi numerici.
# La validazione completa dei valori 0-255 richiede un controllo ulteriore.
pattern_ip = r"\b(?:\d{1,3}\.){3}\d{1,3}\b"
indirizzi = re.findall(pattern_ip, testo)
print("Indirizzi individuati:")
for indirizzo in indirizzi:
    print("-", indirizzo)

# Ricerca di codici evento del tipo E seguito da tre cifre.
codici = re.findall(r"\bE\d{3}\b", testo)
print("Codici evento:", codici)

# search() restituisce la prima corrispondenza oppure None.
corrispondenza = re.search(r"\bLOGIN_(OK|FAIL)\b", testo)
if corrispondenza:
    print("Primo evento di login:", corrispondenza.group(0))

# finditer() permette di leggere tutte le occorrenze con posizione.
for match in re.finditer(r"\bLOGIN_(?:OK|FAIL)\b", testo):
    print(f"{match.group()} trovato alla posizione {match.start()}")
