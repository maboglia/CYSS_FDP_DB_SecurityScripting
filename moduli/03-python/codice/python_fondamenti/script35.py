# SCRIPT 35 - List comprehension
# Forma generale: nuova_lista = [espressione for elemento in iterabile]
numeri = [1, 2, 3, 4, 5, 6]

# Crea una nuova lista contenente il quadrato di ogni numero.
quadrati = [numero ** 2 for numero in numeri]
print("Quadrati:", quadrati)

# La condizione if filtra gli elementi: qui selezioniamo i numeri pari.
numeri_pari = [numero for numero in numeri if numero % 2 == 0]
print("Numeri pari:", numeri_pari)

# È possibile trasformare gli elementi e filtrare nella stessa espressione.
pari_al_quadrato = [numero ** 2 for numero in numeri if numero % 2 == 0]
print("Quadrati dei numeri pari:", pari_al_quadrato)

# Esempio: normalizzare nomi eliminando spazi e convertendo in minuscolo.
nomi = [" Anna ", "LUCA", " Marta "]
nomi_puliti = [nome.strip().lower() for nome in nomi]
print("Nomi normalizzati:", nomi_puliti)
