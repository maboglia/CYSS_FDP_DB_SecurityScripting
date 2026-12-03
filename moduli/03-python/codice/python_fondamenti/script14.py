
# SCRIPT 14 - f-string e formattazione

utente = "luca"
percentuale = 93.4567
durata = 4.5
codice = 27

# 1. Inserimento di una variabile in una stringa
# La sintassi f"..." permette di inserire variabili
# direttamente all'interno delle parentesi graffe {}.
print(f"Utente: {utente}")

# 2. Formattazione dei numeri decimali
# :.2f significa:
#   :   inizia la specifica di formattazione
#   .2  mostra esattamente 2 cifre dopo la virgola
#   f   formatta il valore come numero decimale
# 93.4567 diventa 93.46 (arrotondamento).
print(f"Percentuale: {percentuale:.2f}%")

# 3. Larghezza del campo e cifre decimali
# :6.1f significa:
#   6   riserva uno spazio di almeno 6 caratteri
#   .1  mostra una cifra decimale
#   f   formato numerico decimale
# Se necessario, vengono inseriti spazi a sinistra.
print(f"Durata: {durata:6.1f} secondi")

# 4. Formattazione con zeri iniziali
# :04d significa:
#   0   riempie gli spazi disponibili con degli zeri
#   4   riserva almeno 4 caratteri
#   d   rappresenta un numero intero (decimal integer)
# Il valore 27 viene visualizzato come 0027.
print(f"Codice numerico: {codice:04d}")

# 5. Allineamento del testo
# :<15 significa:
#   <   allinea il testo a sinistra
#   15  riserva uno spazio di almeno 15 caratteri
print(f"{'EVENTO':<15}{'ESITO':>10}")

# :>10 significa:
#   >   allinea il testo a destra
#   10  riserva uno spazio di almeno 10 caratteri
# L'utilizzo di larghezze fisse permette di creare colonne ordinate.
print(f"{'Login':<15}{'OK':>10}")
