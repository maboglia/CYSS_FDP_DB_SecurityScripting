# SCRIPT 26 - Generare numeri casuali
import random

numero = random.randint(1, 10)  # estremi inclusi
print("Numero casuale:", numero)

elementi = ["analisi", "backup", "monitoraggio"]
print("Attività estratta:", random.choice(elementi))

# Esempio di estrazione senza ripetizione.
print("Due attività:", random.sample(elementi, k=2))
