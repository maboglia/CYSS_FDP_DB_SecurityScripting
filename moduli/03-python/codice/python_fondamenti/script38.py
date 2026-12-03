# SCRIPT 38 - Scope: ambito di visibilità delle variabili
# Lo scope definisce dove una variabile può essere utilizzata.
nome_corso = "Fondamenti di Programmazione"  # variabile globale

def mostra_corso():
    # Una funzione può leggere una variabile globale.
    print("Corso:", nome_corso)
    # Questa variabile è locale: esiste solo durante la funzione.
    questa_variabile = "variabile locale"
    print(questa_variabile)

mostra_corso()

# La riga seguente genererebbe NameError: la variabile è locale.
# print(questa_variabile)

def aggiorna_contatore():
    # global dichiara che vogliamo modificare la variabile globale.
    global contatore
    contatore += 1

contatore = 0
aggiorna_contatore()
print("Contatore:", contatore)

# Spesso è preferibile usare parametri e return invece di global.
def incrementa(valore):
    return valore + 1

contatore = incrementa(contatore)
print("Contatore aggiornato:", contatore)
