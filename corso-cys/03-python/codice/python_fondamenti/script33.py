# SCRIPT 33 - Iterabili
# Un iterabile può essere percorso elemento per elemento: liste, tuple,
# stringhe, set e dizionari sono esempi di iterabili.
nomi = ["Anna", "Luca", "Marta"]
codice = "CYS2026"
porte = (22, 80, 443)

# Il for legge un elemento alla volta.
for nome in nomi:
    print("Studente:", nome)

# Una stringa è un iterabile di caratteri.
for carattere in codice:
    print(carattere)

# range() produce una sequenza di numeri.
for numero in range(1, 4):
    print("Tentativo", numero)

# enumerate() fornisce indice ed elemento. start=1 avvia da 1.
for indice, porta in enumerate(porte, start=1):
    print(f"{indice}. Porta: {porta}")

# Un dizionario iterato direttamente restituisce le chiavi.
servizi = {"ssh": 22, "http": 80, "https": 443}
for servizio in servizi:
    print("Servizio:", servizio)

# items() restituisce coppie chiave/valore.
for servizio, porta in servizi.items():
    print(f"{servizio} usa la porta {porta}")
