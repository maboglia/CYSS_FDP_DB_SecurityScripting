# SCRIPT 40 - Mini programma bancario
# Esercizio riepilogativo su funzioni, cicli, condizioni e input.
# È una simulazione locale: non è un sistema bancario reale.
saldo = 1000.00

def mostra_saldo():
    """Visualizza il saldo corrente."""
    print(f"Saldo disponibile: € {saldo:.2f}")

def deposita(importo):
    """Aggiunge al saldo un importo positivo."""
    global saldo
    if importo <= 0:
        print("L'importo deve essere maggiore di zero.")
    else:
        saldo += importo
        print("Deposito effettuato.")

def preleva(importo):
    """Sottrae l'importo se positivo e non superiore al saldo."""
    global saldo
    if importo <= 0:
        print("L'importo deve essere maggiore di zero.")
    elif importo > saldo:
        print("Saldo insufficiente.")
    else:
        saldo -= importo
        print("Prelievo effettuato.")

while True:
    print("\\n--- MENU BANCOMAT DIDATTICO ---")
    print("1. Visualizza saldo")
    print("2. Deposita")
    print("3. Preleva")
    print("0. Esci")
    scelta = input("Seleziona un'operazione: ").strip()

    if scelta == "1":
        mostra_saldo()
    elif scelta == "2":
        importo = float(input("Importo da depositare (€): "))
        deposita(importo)
    elif scelta == "3":
        importo = float(input("Importo da prelevare (€): "))
        preleva(importo)
    elif scelta == "0":
        print("Operazione terminata.")
        break
    else:
        print("Scelta non valida.")
