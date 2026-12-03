# SCRIPT 18 - Countdown timer
import time

secondi = int(input("Da quanti secondi partire? "))

while secondi > 0:
    print(f"Tempo rimanente: {secondi}")
    time.sleep(1)
    secondi -= 1

print("Tempo scaduto!")
