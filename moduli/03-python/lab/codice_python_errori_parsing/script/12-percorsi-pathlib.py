"""
SCRIPT 12 - Gestione dei percorsi con pathlib
Obiettivo: costruire percorsi in modo indipendente dal sistema operativo.
"""

from pathlib import Path

# Path.cwd() restituisce la cartella di lavoro corrente.
cartella_corrente = Path.cwd()
print(f"Cartella corrente: {cartella_corrente}")

# Costruzione del percorso: / funziona come operatore di concatenazione dei Path.
percorso_log = cartella_corrente / "dati" / "access.log"
print(f"Percorso del log: {percorso_log}")

# Verifica dell'esistenza e del tipo di elemento.
if percorso_log.exists() and percorso_log.is_file():
    print("Il file di log esiste.")
    print(f"Dimensione: {percorso_log.stat().st_size} byte")

    # read_text() legge tutto il file e restituisce una stringa.
    contenuto = percorso_log.read_text(encoding="utf-8")
    print(f"Righe presenti: {len(contenuto.splitlines())}")
else:
    print("File non trovato. Controlla il percorso.")

# Esempio: creare una cartella se non esiste già.
cartella_report = cartella_corrente / "report"
cartella_report.mkdir(exist_ok=True)
print(f"Cartella report pronta: {cartella_report}")
