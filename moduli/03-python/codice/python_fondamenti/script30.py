# SCRIPT 30 - Definire e richiamare funzioni
def calcola_media(valori):
    """Restituisce la media di una sequenza di numeri."""
    if len(valori) == 0:
        return None
    return sum(valori) / len(valori)


def mostra_risultato(media):
    if media is None:
        print("Nessun dato disponibile.")
    else:
        print(f"Media: {media:.2f}")


voti = [24, 27, 30]
risultato = calcola_media(voti)
mostra_risultato(risultato)
