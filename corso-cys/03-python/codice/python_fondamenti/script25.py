# SCRIPT 25 - Punto ristoro: menu, ordini e totale
menu = {
    "acqua": 1.00,
    "panino": 4.50,
    "succo": 2.00,
    "frutto": 1.20
}
totale = 0.0

print("MENU")
for prodotto, prezzo in menu.items():
    print(f"- {prodotto}: € {prezzo:.2f}")

while True:
    scelta = input("Cosa desideri? (fine per chiudere): ").strip().lower()
    if scelta == "fine":
        break
    if scelta in menu:
        totale += menu[scelta]
        print(f"Aggiunto {scelta}. Totale parziale: € {totale:.2f}")
    else:
        print("Prodotto non disponibile.")

print(f"Totale da pagare: € {totale:.2f}")
