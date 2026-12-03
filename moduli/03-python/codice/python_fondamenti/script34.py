# SCRIPT 34 - Operatori di appartenenza: in e not in
# in verifica se un elemento è presente; not in verifica che sia assente.
utenti_autorizzati = ["anna", "luca", "marta"]
utente = input("Nome utente: ").strip().lower()

if utente in utenti_autorizzati:
    print("Utente presente nell'elenco.")
else:
    print("Utente non presente nell'elenco.")

# Gli operatori funzionano anche con i set.
indirizzi_bloccati = {"192.0.2.10", "192.0.2.25"}
indirizzo_ip = input("Indirizzo IP da controllare: ").strip()

if indirizzo_ip not in indirizzi_bloccati:
    print("Indirizzo non presente nella lista di blocco.")
else:
    print("Attenzione: indirizzo presente nella lista di blocco.")

# Con le stringhe, in verifica la presenza di una sottostringa.
testo = "errore di autenticazione"
if "autenticazione" in testo:
    print("Nel messaggio compare la parola autenticazione.")
