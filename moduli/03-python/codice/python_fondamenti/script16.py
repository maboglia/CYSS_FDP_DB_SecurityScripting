# SCRIPT 16 - Calcolo dell'interesse composto
capitale = float(input("Capitale iniziale (€): "))
tasso = float(input("Tasso annuo (%): "))
anni = int(input("Numero di anni: "))

montante = capitale * (1 + tasso / 100) ** anni
interessi = montante - capitale

print(f"Montante finale: € {montante:.2f}")
print(f"Interessi maturati: € {interessi:.2f}")
