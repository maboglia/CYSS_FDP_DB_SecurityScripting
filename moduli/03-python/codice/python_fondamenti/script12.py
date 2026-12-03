# SCRIPT 12 - Metodi utili delle stringhe
messaggio = "  Accesso NON autorizzato  "

print(messaggio.upper())
print(messaggio.lower())
print(messaggio.strip())              # elimina spazi ai bordi
print(messaggio.replace("NON", "non"))
print(messaggio.startswith("  Accesso"))
print(messaggio.count("a"))

# Le stringhe sono immutabili: i metodi restituiscono una nuova stringa.
pulito = messaggio.strip().lower()
print("Originale:", messaggio)
print("Nuova stringa:", pulito)
