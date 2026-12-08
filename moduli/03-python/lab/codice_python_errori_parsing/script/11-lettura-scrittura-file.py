"""
SCRIPT 11 - Lettura e scrittura di file di testo
Obiettivo: usare with open() per gestire automaticamente la chiusura dei file.
"""

nome_file = "appunti.txt"

# Scrittura: mode="w" crea il file o sovrascrive il contenuto esistente.
with open(nome_file, "w", encoding="utf-8") as file:
    file.write("Primo evento: sistema avviato\n")
    file.write("Secondo evento: utente autenticato\n")

print(f"File '{nome_file}' scritto correttamente.")

# Lettura: mode="r" apre il file in sola lettura.
try:
    with open(nome_file, "r", encoding="utf-8") as file:
        contenuto = file.read()
        print("\n--- Contenuto del file ---")
        print(contenuto)

except FileNotFoundError:
    print(f"Il file '{nome_file}' non esiste.")

except OSError as errore:
    print(f"Problema durante l'accesso al file: {errore}")
