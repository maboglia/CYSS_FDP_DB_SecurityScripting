"""
SCRIPT 15 - Lettura e parsing di un file di log
Obiettivo: trasformare ogni riga testuale in un record strutturato.
"""

from pathlib import Path

PERCORSO_LOG = Path(__file__).parent.parent / "dati" / "access.log"


def analizza_riga(riga):
    """
    Formato atteso:
    AAAA-MM-GG HH:MM:SS IP username LOGIN_OK|LOGIN_FAIL

    Restituisce un dizionario oppure None se la riga non rispetta il formato.
    """
    campi = riga.strip().split()

    if len(campi) != 5:
        return None

    data, ora, ip, username, evento = campi

    if evento not in ("LOGIN_OK", "LOGIN_FAIL"):
        return None

    return {
        "data": data,
        "ora": ora,
        "ip": ip,
        "username": username,
        "evento": evento
    }


def main():
    try:
        with PERCORSO_LOG.open("r", encoding="utf-8") as file:
            for numero_riga, riga in enumerate(file, start=1):
                if not riga.strip():
                    continue

                record = analizza_riga(riga)

                if record is None:
                    print(f"Riga {numero_riga} ignorata: formato non valido.")
                else:
                    print(record)

    except FileNotFoundError:
        print(f"File non trovato: {PERCORSO_LOG}")
    except OSError as errore:
        print(f"Errore di lettura: {errore}")


if __name__ == "__main__":
    main()
