# SCRIPT 28 - Morra cinese
import random

opzioni = ["sasso", "carta", "forbici"]
computer = random.choice(opzioni)
utente = input("Scegli sasso, carta o forbici: ").strip().lower()

if utente not in opzioni:
    print("Scelta non valida.")
elif utente == computer:
    print(f"Pareggio: entrambi {utente}.")
elif (utente == "sasso" and computer == "forbici"
      or utente == "carta" and computer == "sasso"
      or utente == "forbici" and computer == "carta"):
    print(f"Hai vinto: {utente} batte {computer}.")
else:
    print(f"Hai perso: {computer} batte {utente}.")
