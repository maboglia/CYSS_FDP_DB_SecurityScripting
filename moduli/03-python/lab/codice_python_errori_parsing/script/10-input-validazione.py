"""
SCRIPT 10 - Input e validazione dei dati
Obiettivo: controllare i dati inseriti dall'utente prima di utilizzarli.
"""

def chiedi_numero(messaggio):
    """Continua a chiedere un numero finché l'utente non ne inserisce uno valido."""
    while True:
        testo = input(messaggio).strip()

        try:
            return float(testo)
        except ValueError:
            print("Valore non valido: inserisci un numero, ad esempio 12 oppure 3.5.")


def chiedi_operazione():
    """Accetta esclusivamente le quattro operazioni indicate."""
    operazioni = ("+", "-", "*", "/")

    while True:
        operazione = input("Operazione (+, -, *, /): ").strip()

        if operazione in operazioni:
            return operazione

        print("Operazione non valida.")


print("=== Calcolatrice robusta ===")
a = chiedi_numero("Primo numero: ")
operazione = chiedi_operazione()
b = chiedi_numero("Secondo numero: ")

if operazione == "+":
    risultato = a + b
elif operazione == "-":
    risultato = a - b
elif operazione == "*":
    risultato = a * b
else:
    if b == 0:
        risultato = None
        print("Errore: divisione per zero.")
    else:
        risultato = a / b

if risultato is not None:
    print(f"Risultato: {risultato:.2f}")
