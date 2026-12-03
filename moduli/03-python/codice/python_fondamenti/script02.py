# SCRIPT 02 - Tipi di dato e conversione (casting)
eta_testo = "21"                 # input testuale
eta = int(eta_testo)             # conversione in intero
temperatura = float("21.5")      # conversione in numero decimale
utente_verificato = bool(1)      # conversione in booleano
codice_testo = str(404)          # conversione in stringa

print(type(eta), eta)
print(type(temperatura), temperatura)
print(type(utente_verificato), utente_verificato)
print(type(codice_testo), codice_testo)

# Attenzione: bool("False") restituisce True perché la stringa non è vuota.
print("bool('False') =", bool("False"))
