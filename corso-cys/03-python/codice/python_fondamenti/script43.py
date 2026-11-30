# SCRIPT 43 - Gioco dell'impiccato (Hangman)
# Esercizio riepilogativo: stringhe, liste, set, cicli, condizioni e input.
import random

parole = ["python", "rete", "server", "firewall", "sicurezza"]
parola_segreta = random.choice(parole)

lettere_indovinate = set()
lettere_errate = set()
tentativi_massimi = 6

print("GIOCO DELL'IMPICCATO")
print("Indovina la parola, una lettera alla volta.")

while len(lettere_errate) < tentativi_massimi:
    # Le lettere non ancora indovinate vengono rappresentate da "_".
    visualizzazione = [
        lettera if lettera in lettere_indovinate else "_"
        for lettera in parola_segreta
    ]

    print("\\nParola:", " ".join(visualizzazione))
    print("Errori:", ", ".join(sorted(lettere_errate)) or "nessuno")
    print(f"Tentativi rimasti: {tentativi_massimi - len(lettere_errate)}")

    # Se non ci sono più trattini, tutte le lettere sono state indovinate.
    if "_" not in visualizzazione:
        print("Complimenti! Hai indovinato la parola.")
        break

    scelta = input("Inserisci una lettera: ").strip().lower()

    # Controlliamo che sia stata inserita una sola lettera alfabetica.
    if len(scelta) != 1 or not scelta.isalpha():
        print("Inserisci una sola lettera.")
        continue

    # Una lettera già provata non deve essere conteggiata di nuovo.
    if scelta in lettere_indovinate or scelta in lettere_errate:
        print("Hai già provato questa lettera.")
        continue

    if scelta in parola_segreta:
        lettere_indovinate.add(scelta)
        print("Lettera presente!")
    else:
        lettere_errate.add(scelta)
        print("Lettera assente.")
else:
    # Il while-else viene eseguito se il ciclo termina senza break.
    print(f"Hai terminato i tentativi. La parola era: {parola_segreta}")
