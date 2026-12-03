# SCRIPT 06 - Selezione con if / elif / else
temperatura = float(input("Temperatura rilevata (°C): "))

if temperatura >= 30:
    print("Temperatura elevata: verificare il raffreddamento.")
elif temperatura >= 18:
    print("Temperatura nella fascia ordinaria.")
else:
    print("Temperatura bassa: verificare il sensore.")

# Esempio con classificazione di un codice di risposta.
codice = 403
if codice == 200:
    print("Richiesta completata")
elif codice == 403:
    print("Accesso negato")
elif codice == 404:
    print("Risorsa non trovata")
else:
    print("Codice non gestito")
