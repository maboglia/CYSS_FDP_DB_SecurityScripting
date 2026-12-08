"""
SCRIPT 45 - Tuple: dati ordinati e non modificabili
Obiettivo: comprendere quando usare una tupla invece di una lista.
"""

# Una tupla è ordinata, permette duplicati, ma non può essere modificata.
coordinate_server = (45.07, 7.68)
porta_servizio = ( "HTTPS", 443 )

print("Latitudine:", coordinate_server[0])
print("Servizio:", porta_servizio[0])
print("Porta:", porta_servizio[1])

# Unpacking: assegna ogni elemento a una variabile.
servizio, porta = porta_servizio
print(f"Servizio {servizio} in ascolto sulla porta {porta}")

# Una tupla con un solo elemento richiede la virgola.
singolo_valore = ("admin",)
print(type(singolo_valore))

# Le tuple possono essere usate per restituire più valori da una funzione.
def calcola_min_max(valori):
    return min(valori), max(valori)

temperature = [19, 22, 18, 25, 21]
minima, massima = calcola_min_max(temperature)
print(f"Temperatura minima: {minima}; massima: {massima}")

# Questa istruzione genererebbe TypeError:
# porta_servizio[1] = 8443
