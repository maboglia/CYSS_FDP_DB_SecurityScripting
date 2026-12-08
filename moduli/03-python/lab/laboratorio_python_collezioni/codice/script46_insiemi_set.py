"""
SCRIPT 46 - Insiemi (set): valori univoci e operazioni insiemistiche
Obiettivo: eliminare duplicati e confrontare gruppi di elementi.
"""

# Un set contiene elementi univoci e non mantiene un indice posizionale.
ip_primo_log = {"192.168.1.10", "192.168.1.20", "192.168.1.10"}
ip_secondo_log = {"192.168.1.20", "10.0.0.8"}

print("IP distinti nel primo log:", ip_primo_log)

# Aggiunta e rimozione.
ip_primo_log.add("172.16.0.5")
ip_primo_log.discard("192.168.1.99")  # non genera errore se assente

# Operazioni tra insiemi.
print("IP presenti in entrambi:", ip_primo_log & ip_secondo_log)  # intersezione
print("Tutti gli IP:", ip_primo_log | ip_secondo_log)             # unione
print("Solo nel primo:", ip_primo_log - ip_secondo_log)           # differenza
print("IP presenti in uno solo:", ip_primo_log ^ ip_secondo_log)  # differenza simmetrica

# Conversione da lista a set per eliminare i duplicati.
eventi = ["LOGIN_FAIL", "LOGIN_OK", "LOGIN_FAIL", "LOGOUT"]
eventi_unici = set(eventi)
print("Tipi di evento distinti:", eventi_unici)

# Per ottenere nuovamente una lista ordinata:
print("Eventi ordinati:", sorted(eventi_unici))
