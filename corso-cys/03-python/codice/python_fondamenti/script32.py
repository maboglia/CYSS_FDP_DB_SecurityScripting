# SCRIPT 32 - Numero variabile di argomenti
def somma(*numeri):
    """*args raccoglie gli argomenti posizionali in una tupla."""
    return sum(numeri)


def mostra_configurazione(**opzioni):
    """**kwargs raccoglie gli argomenti nominati in un dizionario."""
    for chiave, valore in opzioni.items():
        print(f"{chiave}: {valore}")


print("Somma:", somma(3, 5, 7, 10))
mostra_configurazione(host="localhost", porta=8000, debug=True)
