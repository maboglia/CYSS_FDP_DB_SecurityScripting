# SCRIPT 10 - and, or, not
utente_attivo = True
password_corretta = True
account_bloccato = False

# Per accedere servono entrambe le prime condizioni e account non bloccato.
accesso_consentito = utente_attivo and password_corretta and not account_bloccato
print("Accesso consentito:", accesso_consentito)

porta = 443
servizio_attivo = True
if porta == 443 or porta == 80 and servizio_attivo:
    print("Porta web selezionata")

# Usare parentesi per rendere esplicita la logica desiderata.
if (porta == 443 or porta == 80) and servizio_attivo:
    print("Servizio web attivo")
