# SCRIPT 42 - Cifrario di Cesare (crittografia didattica)
# Ogni lettera viene sostituita da quella che si trova "chiave" posizioni
# più avanti nell'alfabeto. È un metodo storico, NON sicuro per dati reali.

def cifra_cesare(testo, chiave):
    risultato = ""

    for carattere in testo:
        # Gestiamo separatamente lettere minuscole e maiuscole ASCII.
        if "a" <= carattere <= "z":
            base = ord("a")  # codice Unicode della lettera iniziale
            posizione = ord(carattere) - base
            nuova_posizione = (posizione + chiave) % 26
            risultato += chr(base + nuova_posizione)
        elif "A" <= carattere <= "Z":
            base = ord("A")
            posizione = ord(carattere) - base
            nuova_posizione = (posizione + chiave) % 26
            risultato += chr(base + nuova_posizione)
        else:
            # Spazi, numeri e punteggiatura rimangono invariati.
            risultato += carattere

    return risultato

messaggio = input("Messaggio da cifrare: ")
chiave = int(input("Chiave numerica (es. 3): "))

cifrato = cifra_cesare(messaggio, chiave)
decifrato = cifra_cesare(cifrato, -chiave)

print("Testo cifrato:", cifrato)
print("Testo decifrato:", decifrato)

# ord() converte un carattere nel suo codice numerico.
# chr() converte un codice numerico nel carattere corrispondente.
# % 26 mantiene la posizione nell'intervallo 0-25, facendo ripartire
# l'alfabeto dopo la lettera z.
