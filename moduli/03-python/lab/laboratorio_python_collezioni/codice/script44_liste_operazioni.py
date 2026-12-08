"""
SCRIPT 44 - Liste: creazione, accesso e modifica
Obiettivo: approfondire la lista come collezione ordinata e modificabile.
"""

# Una lista può contenere più valori, anche ripetuti.
studenti = ["Anna", "Luca", "Marta", "Luca"]

# Accesso tramite indice: gli indici partono da zero.
print("Primo studente:", studenti[0])
print("Ultimo studente:", studenti[-1])

# Modifica di un elemento.
studenti[1] = "Marco"

# Aggiunta e rimozione.
studenti.append("Sara")          # aggiunge in fondo
studenti.insert(1, "Paolo")      # inserisce nella posizione indicata
studenti.remove("Luca")          # rimuove la prima occorrenza
ultimo = studenti.pop()          # rimuove e restituisce l'ultimo elemento

print("Elenco aggiornato:", studenti)
print("Elemento rimosso con pop():", ultimo)

# Altre operazioni frequenti.
print("Numero di elementi:", len(studenti))
print("Marta è presente?", "Marta" in studenti)

# Ordinamento: sort() modifica la lista originale.
studenti.sort()
print("Ordinamento alfabetico:", studenti)

# sorted() crea invece una nuova lista ordinata.
studenti_per_nome = sorted(studenti, reverse=True)
print("Ordine inverso, nuova lista:", studenti_per_nome)
print("Lista originale ancora ordinata:", studenti)
