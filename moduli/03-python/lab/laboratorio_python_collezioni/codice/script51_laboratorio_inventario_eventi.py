"""
SCRIPT 51 - Laboratorio: analisi di eventi con le collezioni
Obiettivo: combinare liste, tuple, set e dizionari in un piccolo strumento SOC.

Il programma legge ../dati/access.log e produce statistiche.
Formato riga:
AAAA-MM-GG HH:MM:SS IP username LOGIN_OK|LOGIN_FAIL
"""

from collections import Counter, defaultdict
from pathlib import Path

PERCORSO_LOG = Path(__file__).parent.parent / "dati" / "access.log"


def parsing_riga(riga):
    """Restituisce una tupla con i campi della riga, oppure None se non valida."""
    campi = riga.strip().split()

    if len(campi) != 5:
        return None

    data, ora, ip, username, tipo_evento = campi

    if tipo_evento not in {"LOGIN_OK", "LOGIN_FAIL"}:
        return None

    # La tupla rappresenta un record che non deve essere modificato.
    return (data, ora, ip, username, tipo_evento)


def carica_eventi(percorso):
    """Carica gli eventi validi in una lista di tuple."""
    eventi = []
    righe_scartate = 0

    with percorso.open("r", encoding="utf-8") as file:
        for riga in file:
            if not riga.strip():
                continue

            record = parsing_riga(riga)
            if record is None:
                righe_scartate += 1
            else:
                eventi.append(record)

    return eventi, righe_scartate


def crea_report(eventi, righe_scartate):
    """Elabora la collezione di record e stampa il riepilogo."""
    conteggio_eventi = Counter()
    fallimenti_utente = Counter()
    fallimenti_ip = Counter()
    eventi_per_ip = defaultdict(list)
    utenti = set()
    indirizzi_ip = set()

    for data, ora, ip, username, tipo_evento in eventi:
        conteggio_eventi[tipo_evento] += 1
        utenti.add(username)
        indirizzi_ip.add(ip)
        eventi_per_ip[ip].append(tipo_evento)

        if tipo_evento == "LOGIN_FAIL":
            fallimenti_utente[username] += 1
            fallimenti_ip[ip] += 1

    print("\n========== REPORT COLLEZIONI / LOG ==========")
    print(f"Eventi validi: {len(eventi)}")
    print(f"Righe scartate: {righe_scartate}")
    print(f"Login riusciti: {conteggio_eventi['LOGIN_OK']}")
    print(f"Login falliti:  {conteggio_eventi['LOGIN_FAIL']}")
    print(f"Utenti distinti: {len(utenti)}")
    print(f"Indirizzi IP distinti: {len(indirizzi_ip)}")

    print("\nFallimenti per utente:")
    for username, totale in fallimenti_utente.most_common():
        print(f"  {username}: {totale}")

    print("\nFallimenti per IP:")
    for ip, totale in fallimenti_ip.most_common():
        print(f"  {ip}: {totale}")

    print("\nIP con almeno 3 tentativi falliti:")
    ip_sospetti = [
        (ip, totale)
        for ip, totale in fallimenti_ip.items()
        if totale >= 3
    ]

    if ip_sospetti:
        for ip, totale in sorted(ip_sospetti, key=lambda elemento: elemento[1], reverse=True):
            print(f"  ATTENZIONE: {ip} -> {totale} tentativi")
    else:
        print("  Nessun IP supera la soglia.")

    print("\nTipi di evento osservati per IP:")
    for ip, elenco in eventi_per_ip.items():
        print(f"  {ip}: {elenco}")

    print("=============================================")


def main():
    try:
        eventi, righe_scartate = carica_eventi(PERCORSO_LOG)
        crea_report(eventi, righe_scartate)
    except FileNotFoundError:
        print(f"File non trovato: {PERCORSO_LOG}")
    except PermissionError:
        print("Permessi insufficienti per leggere il file.")
    except OSError as errore:
        print(f"Errore durante la lettura: {errore}")


if __name__ == "__main__":
    main()
