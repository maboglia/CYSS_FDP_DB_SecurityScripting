# SCRIPT 13 - Indici e porzioni di stringa
testo = "CYBERSECURITY"

# Gli indici partono da zero.
print("Primo carattere:", testo[0])
print("Ultimo carattere:", testo[-1])
print("Dal carattere 0 al 4 escluso:", testo[0:4])
print("Dal carattere 4 alla fine:", testo[4:])
print("Un carattere ogni due:", testo[::2])
print("Stringa al contrario:", testo[::-1])

# Verificare sempre che l'indice esista: testo[100] genera IndexError.
