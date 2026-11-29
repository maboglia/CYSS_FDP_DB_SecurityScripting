# SCRIPT 14 - f-string e formattazione
utente = "luca"
percentuale = 93.4567
durata = 4.5
codice = 27

print(f"Utente: {utente}")
print(f"Percentuale: {percentuale:.2f}%")
print(f"Durata: {durata:6.1f} secondi")
print(f"Codice numerico: {codice:04d}")  # 0027
print(f"{'EVENTO':<15}{'ESITO':>10}")
print(f"{'Login':<15}{'OK':>10}")
