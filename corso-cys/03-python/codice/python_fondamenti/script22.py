# SCRIPT 22 - Lista di liste (tabella)
magazzino = [
    ["Cavo Ethernet", 12],
    ["Mouse", 8],
    ["Tastiera", 5],
]

for prodotto in magazzino:
    nome = prodotto[0]
    quantita = prodotto[1]
    print(f"{nome}: {quantita} pezzi")

# Accesso a un elemento: riga 0, colonna 1.
print("Quantità del primo prodotto:", magazzino[0][1])
