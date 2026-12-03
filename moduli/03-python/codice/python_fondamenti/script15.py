# SCRIPT 15 - Ripetere un'operazione con while
password_corretta = "python123"
tentativo = ""
numero_tentativi = 0
massimo = 3

while tentativo != password_corretta and numero_tentativi < massimo:
    tentativo = input("Password didattica: ")
    numero_tentativi += 1

if tentativo == password_corretta:
    print("Accesso simulato consentito.")
else:
    print("Numero massimo di tentativi raggiunto.")

# Esempio: while continua finché la condizione è True.
