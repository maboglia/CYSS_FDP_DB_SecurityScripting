# SCRIPT 23 - Quiz a risposta multipla
domande = [
    ("Quale tipo rappresenta True o False?", "bool"),
    ("Quale funzione acquisisce testo da tastiera?", "input"),
    ("Quale parola avvia una condizione?", "if"),
]
punteggio = 0

for domanda, risposta_corretta in domande:
    risposta = input(domanda + " ").strip().lower()
    if risposta == risposta_corretta:
        print("Corretto!")
        punteggio += 1
    else:
        print("Risposta non corretta.")

print(f"Punteggio finale: {punteggio}/{len(domande)}")
