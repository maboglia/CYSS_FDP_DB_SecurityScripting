# SCRIPT 07 - Calcolatrice con selezione dell'operazione
primo = float(input("Primo numero: "))
operatore = input("Operazione (+, -, *, /): ")
secondo = float(input("Secondo numero: "))

if operatore == "+":
    risultato = primo + secondo
elif operatore == "-":
    risultato = primo - secondo
elif operatore == "*":
    risultato = primo * secondo
elif operatore == "/":
    if secondo != 0:
        risultato = primo / secondo
    else:
        risultato = None
        print("Errore: divisione per zero.")
else:
    risultato = None
    print("Operatore non riconosciuto.")

if risultato is not None:
    print(f"Risultato: {risultato}")
