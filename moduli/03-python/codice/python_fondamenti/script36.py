# SCRIPT 36 - Istruzione match-case
# match-case confronta un valore con diversi casi possibili.
# È disponibile da Python 3.10; il simbolo _ indica il caso predefinito.
codice_http = int(input("Codice HTTP (200, 403, 404, 500): "))

match codice_http:
    case 200:
        print("200 - Richiesta completata.")
    case 403:
        print("403 - Accesso negato.")
    case 404:
        print("404 - Risorsa non trovata.")
    case 500:
        print("500 - Errore interno del server.")
    case _:
        print("Codice non gestito.")

# Il simbolo | consente di associare più valori allo stesso caso.
giorno = input("Giorno della settimana: ").strip().lower()

match giorno:
    case "sabato" | "domenica":
        print("Fine settimana.")
    case "lunedì" | "martedì" | "mercoledì" | "giovedì" | "venerdì":
        print("Giorno lavorativo.")
    case _:
        print("Nome del giorno non riconosciuto.")
