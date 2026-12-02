# SCRIPT 09 - Conversione Celsius / Fahrenheit
valore = float(input("Temperatura da convertire: "))
unita = input("Unità di partenza (C/F): ").strip().upper()

if unita == "C":
    risultato = valore * 9 / 5 + 32
    print(f"{valore:.1f} °C = {risultato:.1f} °F")
elif unita == "F":
    risultato = (valore - 32) * 5 / 9
    print(f"{valore:.1f} °F = {risultato:.1f} °C")
else:
    print("Scegliere C oppure F.")
