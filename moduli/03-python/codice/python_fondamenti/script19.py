# SCRIPT 19 - Cicli annidati: tavola pitagorica ridotta
for riga in range(1, 6):
    for colonna in range(1, 6):
        print(f"{riga * colonna:3}", end=" ")
    print()  # A capo al termine di ogni riga

# Il ciclo interno viene completato per ogni iterazione del ciclo esterno.
