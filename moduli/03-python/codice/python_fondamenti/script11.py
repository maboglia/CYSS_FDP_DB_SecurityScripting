# SCRIPT 11 - Operatore condizionale (espressione ternaria)
tentativi = 2
stato = "attenzione" if tentativi >= 3 else "regolare"
print("Stato account:", stato)

numero = int(input("Inserisci un numero: "))
parita = "pari" if numero % 2 == 0 else "dispari"
print(f"Il numero è {parita}.")
