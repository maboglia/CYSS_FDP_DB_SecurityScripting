# SCRIPT 08 - Conversione tra chilogrammi e libbre
peso = float(input("Inserisci il peso: "))
unita = input("Unità di partenza (kg/lb): ").strip().lower()

if unita == "kg":
    convertito = peso * 2.20462
    print(f"{peso:.2f} kg = {convertito:.2f} lb")
elif unita == "lb":
    convertito = peso / 2.20462
    print(f"{peso:.2f} lb = {convertito:.2f} kg")
else:
    print("Unità non riconosciuta.")
