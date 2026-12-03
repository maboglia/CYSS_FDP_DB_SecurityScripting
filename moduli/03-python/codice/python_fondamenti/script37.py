# SCRIPT 37 - Moduli
# Un modulo è un file Python che contiene codice riutilizzabile.
# La libreria standard mette a disposizione molti moduli già pronti.
import math
import random
from datetime import date
import statistics as stats  # "as" assegna un alias al modulo.

raggio = 3
# math.pi contiene un'approssimazione di pi greco; pow() eleva a potenza.
area = math.pi * math.pow(raggio, 2)
print(f"Area del cerchio: {area:.2f}")

# randint(a, b) estrae un intero tra a e b, estremi inclusi.
print("Numero casuale:", random.randint(1, 100))

# date.today() restituisce la data corrente.
print("Data:", date.today())

tempi_risposta = [120, 98, 145, 110, 105]
print("Tempo medio:", stats.mean(tempi_risposta))
print("Mediana:", stats.median(tempi_risposta))

# Approfondimento: creare un file personale .py e importare da esso
# una funzione, ad esempio: from strumenti import calcola_media.
