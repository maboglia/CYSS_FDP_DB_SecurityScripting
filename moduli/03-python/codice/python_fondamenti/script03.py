# SCRIPT 03 - Acquisire dati da tastiera
nome = input("Come ti chiami? ")
anno_nascita_testo = input("In quale anno sei nato? ")

# input() restituisce sempre una stringa: convertiamo il dato numerico.
anno_nascita = int(anno_nascita_testo)
eta = 2026 - anno_nascita

print(f"Ciao {nome}, hai circa {eta} anni.")
