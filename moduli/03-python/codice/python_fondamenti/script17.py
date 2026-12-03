# SCRIPT 17 - Iterare su una sequenza
voti = [28, 25, 26, 29, 30]
totale = 0

for voto in voti:
    print("Voto:", voto)
    totale += voto

media = totale / len(voti)
print(f"Totale: {totale}; media: {media:.2f}")

# range(1, 6) produce 1, 2, 3, 4, 5.
for numero in range(1, 6):
    print(numero)
