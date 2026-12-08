"""
SCRIPT 09 - Gestione delle eccezioni
Obiettivo: distinguere gli errori a runtime e gestire le situazioni anomale.
"""

print("=== Divisione sicura ===")

try:
    numeratore = float(input("Numeratore: "))
    denominatore = float(input("Denominatore: "))
    risultato = numeratore / denominatore

except ValueError:
    # float() genera ValueError se il testo inserito non è un numero valido.
    print("Errore: inserisci valori numerici.")

except ZeroDivisionError:
    # La divisione per zero non è consentita.
    print("Errore: non puoi dividere per zero.")

else:
    # Il blocco else viene eseguito solo se non si sono verificate eccezioni.
    print(f"Risultato: {risultato:.2f}")

finally:
    # finally viene eseguito sia in caso di successo sia in caso di errore.
    print("Operazione terminata.")
