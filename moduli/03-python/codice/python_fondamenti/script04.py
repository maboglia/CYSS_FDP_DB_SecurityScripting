# SCRIPT 04 - Mad Libs: costruire una storia con input e stringhe
luogo = input("Inserisci un luogo: ")
aggettivo = input("Inserisci un aggettivo: ")
strumento = input("Inserisci uno strumento informatico: ")
azione = input("Inserisci un verbo al passato: ")

storia = (
    f"Ieri, nel laboratorio di {luogo}, una squadra {aggettivo} "
    f"ha utilizzato {strumento} e {azione} un problema informatico."
)
print(storia)
