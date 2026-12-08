"""
SCRIPT 16 - Analisi degli eventi e statistiche
Obiettivo: contare gli accessi, aggregare i tentativi falliti e produrre un report.
"""

from collections import Counter
from pathlib import Path

PERCORSO_LOG = Path(__file__).parent.parent / "dati" / "access.log"


def analizza_riga(riga):
    """Converte una riga valida in un dizionario; None se non valida."""
    campi = riga.strip().split()

    if len(campi) != 5:
        return None

    data, ora, ip, username, evento = campi

    if evento not in {"LOGIN_OK", "LOGIN_FAIL"}:
        return None

    return {
        "data": data,
        "ora": ora,
        "ip": ip,
        "username": username,
        "evento": evento
    }


def carica_eventi(percorso):
    """Legge il file e restituisce gli eventi validi e il numero di righe scartate."""
    eventi = []
    righe_scartate = 0

    with percorso.open("r", encoding="utf-8") as file:
        for riga in file:
            if not riga.strip():
                continue

            evento = analizza_riga(riga)
            if evento is None:
                righe_scartate += 1
            else:
                eventi.append(evento)

    return eventi, righe_scartate


def genera_report(eventi, righe_scartate):
    """Calcola le statistiche e stampa un riepilogo leggibile."""
    conteggio_eventi = Counter(evento["evento"] for evento in eventi)
    fallimenti_per_utente = Counter(
        evento["username"]
        for evento in eventi
        if evento["evento"] == "LOGIN_FAIL"
    )
    fallimenti_per_ip = Counter(
        evento["ip"]
        for evento in eventi
        if evento["evento"] == "LOGIN_FAIL"
    )

    print("\n========== REPORT ACCESSI ==========")
    print(f"Eventi validi analizzati: {len(eventi)}")
    print(f"Accessi riusciti: {conteggio_eventi['LOGIN_OK']}")
    print(f"Accessi falliti:  {conteggio_eventi['LOGIN_FAIL']}")
    print(f"Righe non valide: {righe_scartate}")

    print("\nTentativi falliti per utente:")
    if fallimenti_per_utente:
        for username, totale in fallimenti_per_utente.most_common():
            print(f"  {username}: {totale}")
    else:
        print("  Nessun tentativo fallito.")

    print("\nTentativi falliti per indirizzo IP:")
    if fallimenti_per_ip:
        for ip, totale in fallimenti_per_ip.most_common():
            print(f"  {ip}: {totale}")
    else:
        print("  Nessun tentativo fallito.")

    print("\nIP con almeno 3 tentativi falliti:")
    ip_sospetti = [
        (ip, totale)
        for ip, totale in fallimenti_per_ip.items()
        if totale >= 3
    ]

    if ip_sospetti:
        for ip, totale in sorted(ip_sospetti, key=lambda elemento: elemento[1], reverse=True):
            print(f"  ATTENZIONE - {ip}: {totale} tentativi")
    else:
        print("  Nessun IP supera la soglia impostata.")

    print("====================================")


def main():
    try:
        eventi, righe_scartate = carica_eventi(PERCORSO_LOG)
        genera_report(eventi, righe_scartate)

    except FileNotFoundError:
        print(f"File di log non trovato: {PERCORSO_LOG}")
    except PermissionError:
        print("Permessi insufficienti per leggere il file.")
    except OSError as errore:
        print(f"Errore durante la lettura del log: {errore}")


if __name__ == "__main__":
    main()
