# SCRIPT 31 - Parametri predefiniti e keyword arguments
def crea_utente(username, ruolo="utente", attivo=True):
    return {
        "username": username,
        "ruolo": ruolo,
        "attivo": attivo
    }

# Argomenti posizionali e valore predefinito.
utente1 = crea_utente("lbianchi")

# Argomenti nominati: l'ordine non è più importante.
utente2 = crea_utente(username="admin", attivo=False, ruolo="amministratore")

print(utente1)
print(utente2)
