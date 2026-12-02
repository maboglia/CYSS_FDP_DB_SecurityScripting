# SCRIPT 27 - Number guessing game
import random

segreto = random.randint(1, 20)
tentativi = 0

while True:
    scelta = int(input("Indovina il numero (1-20): "))
    tentativi += 1

    if scelta < segreto:
        print("Troppo basso.")
    elif scelta > segreto:
        print("Troppo alto.")
    else:
        print(f"Esatto! Tentativi: {tentativi}")
        break
