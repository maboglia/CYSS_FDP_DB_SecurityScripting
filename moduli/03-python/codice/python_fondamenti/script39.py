# SCRIPT 39 - if __name__ == "__main__"
# Ogni modulo possiede la variabile speciale __name__.
# Se il file viene avviato direttamente, __name__ vale "__main__".
# Se viene importato, __name__ contiene il nome del modulo.

def saluta(nome):
    """Restituisce un messaggio di saluto."""
    return f"Ciao, {nome}!"

def main():
    # Qui inseriamo le istruzioni da eseguire all'avvio diretto.
    nome = input("Come ti chiami? ")
    print(saluta(nome))

# Questo blocco viene eseguito solo avviando direttamente il file.
# Se importiamo il modulo, la funzione main() non parte automaticamente.
if __name__ == "__main__":
    main()
