# SCRIPT 21 - Shopping cart con lista
carrello = []
prezzi = []

while True:
    prodotto = input("Prodotto (INVIO per terminare): ").strip()
    if prodotto == "":
        break
    prezzo = float(input("Prezzo (€): "))
    carrello.append(prodotto)
    prezzi.append(prezzo)

print("\\n--- RIEPILOGO ---")
totale = 0
for indice, prodotto in enumerate(carrello):
    print(f"{indice + 1}. {prodotto}: € {prezzi[indice]:.2f}")
    totale += prezzi[indice]

print(f"Totale: € {totale:.2f}")
