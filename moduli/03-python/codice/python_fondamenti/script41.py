# SCRIPT 41 - Slot machine didattica
# Simulazione testuale senza denaro reale e senza puntate.
import random

simboli = ["ciliegia", "limone", "campana", "stella", "sette"]
crediti = 10

print("SLOT MACHINE - versione didattica")
print("Ogni giro costa 1 credito.")

while crediti > 0:
    print(f"\\nCrediti disponibili: {crediti}")
    comando = input("INVIO per giocare, q per uscire: ").strip().lower()
    if comando == "q":
        break

    # Estrae tre simboli in modo indipendente.
    rulli = [random.choice(simboli) for _ in range(3)]
    print(" | ".join(rulli))
    crediti -= 1

    # Controlliamo prima il caso più specifico: tre simboli uguali.
    if rulli[0] == rulli[1] == rulli[2]:
        crediti += 5
        print("Tre simboli uguali: +5 crediti!")
    elif rulli[0] == rulli[1] or rulli[1] == rulli[2] or rulli[0] == rulli[2]:
        crediti += 2
        print("Due simboli uguali: +2 crediti.")
    else:
        print("Nessuna combinazione.")

print(f"Partita terminata. Crediti finali: {crediti}")
