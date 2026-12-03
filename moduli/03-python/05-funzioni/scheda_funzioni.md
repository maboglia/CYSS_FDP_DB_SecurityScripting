# **Scheda didattica – Le funzioni in Python**

Fondamenti di Programmazione

Python 3.12

Livello EQF 5

**Obiettivo della lezione:** comprendere cosa sono le funzioni, perché si utilizzano e come definirle e richiamarle in Python, imparando a gestire parametri, argomenti e valori restituiti.

## **1. Che cosa sono le funzioni?**

Una funzione è un blocco di codice che svolge un compito specifico e che può essere richiamato più volte nel programma.

Immaginiamo di dover calcolare l'area di un rettangolo. Senza utilizzare una funzione, dovremmo riscrivere ogni volta le istruzioni necessarie.

Con una funzione possiamo scrivere il codice una sola volta e riutilizzarlo quando serve.

**Vantaggi delle funzioni:**

- Riutilizzare il codice.
- Evitare ripetizioni.
- Suddividere un programma complesso in parti più semplici.
- Rendere il codice più leggibile e organizzato.
- Facilitare la manutenzione e il debugging.

## **2. Definire una funzione**

In Python si utilizza la parola chiave `def`.

**Sintassi generale:**

```
def nome_funzione():    # istruzioni da eseguire
```

Esempio:

```
# Definizione della funzionedef saluta():    print("Benvenuto al corso Python!")# Chiamata della funzionesaluta()
```

Attenzione: definire una funzione non significa eseguirla. Il codice viene eseguito soltanto quando la funzione viene richiamata.

## **3. Funzioni con parametri**

Una funzione può ricevere dei dati dall'esterno attraverso i parametri.

```
# La funzione riceve il parametro nomedef saluta(nome):    print(f"Ciao {nome}!")# Richiamo della funzione passando un argomentosaluta("Luca")saluta("Marco")saluta("Anna")
```

Output:

```
Ciao Luca!
Ciao Marco!
Ciao Anna!
```

**Attenzione alla terminologia:**

- Parametro: variabile indicata nella definizione della funzione (`nome`).
- Argomento: valore passato quando richiamiamo la funzione (`"Luca"`).

## **4. Funzioni con più parametri**

Una funzione può ricevere più parametri.

```
# Funzione per calcolare la sommadef somma(numero1, numero2):    risultato = numero1 + numero2    print(f"La somma è: {risultato}")# Chiamata della funzionesomma(10, 5)somma(20, 30)
```

Output:

```
La somma è: 15
La somma è: 50
```

L'ordine degli argomenti è importante: il primo valore viene assegnato al primo parametro, il secondo al secondo parametro.

## **5. Il valore restituito: return**

Una funzione può restituire un risultato utilizzando l'istruzione `return`.

Questa è una delle caratteristiche più importanti delle funzioni.

```
# Funzione che restituisce la sommadef somma(numero1, numero2):    risultato = numero1 + numero2    return risultato# Memorizziamo il risultato restituitototale = somma(10, 5)# Utilizziamo il risultatoprint(f"Il totale è: {totale}")
```

Output:

```
Il totale è: 15
```

**Differenza tra print() e return**

| print()                                   | return                                            |
| ----------------------------------------- | ------------------------------------------------- |
| Visualizza un risultato sullo schermo     | Restituisce un valore                             |
| Serve per mostrare informazioni           | Serve per trasferire un risultato al chiamante    |
| Non restituisce il risultato visualizzato | Permette di utilizzare il risultato nel programma |

Esempio:

```
# Questa funzione visualizza il risultatodef somma_stampa(a, b):    print(a + b)# Questa funzione restituisce il risultatodef somma_restituisci(a, b):    return a + bsomma_stampa(5, 3)risultato = somma_restituisci(5, 3)print(risultato * 2)
```

## **6. Parametri con valori predefiniti**

Possiamo assegnare un valore predefinito a un parametro.

Se non viene passato un argomento, Python utilizza il valore predefinito.

```
# Il parametro lingua ha un valore predefinitodef saluta(nome, lingua="italiano"):    if lingua == "italiano":        print(f"Ciao {nome}!")    elif lingua == "inglese":        print(f"Hello {nome}!")# Utilizza il valore predefinitosaluta("Luca")# Utilizza il valore specificatosaluta("John", "inglese")
```

Output:

```
Ciao Luca!
Hello John!
```

## **7. Argomenti posizionali e nominali**

Gli argomenti possono essere passati in due modalità.

**Argomenti posizionali:**

```
def presenta(nome, cognome):    print(f"{nome} {cognome}")presenta("Mario", "Rossi")
```

**Argomenti nominali (keyword arguments):**

```
def presenta(nome, cognome):    print(f"{nome} {cognome}")presenta(cognome="Rossi", nome="Mario")
```

Nel secondo caso possiamo modificare l'ordine degli argomenti specificando il nome del parametro.

## **8. Variabili locali e globali**

Le variabili definite all'interno di una funzione sono normalmente locali: possono essere utilizzate soltanto all'interno della funzione.

```
def calcola():    # Variabile locale    risultato = 10 + 20    print(risultato)calcola()# Questo genera un errore:# print(risultato)
```

Una variabile globale viene invece definita al di fuori delle funzioni.

```
# Variabile globalemessaggio = "Benvenuti!"def visualizza():    print(messaggio)visualizza()
```

È buona pratica passare alle funzioni i dati necessari attraverso i parametri, evitando di dipendere eccessivamente dalle variabili globali.

## **9. Una funzione può richiamare un'altra funzione**

Le funzioni possono essere organizzate in modo modulare: una funzione può richiamarne un'altra.

```
# Calcola la sommadef somma(a, b):    return a + b# Calcola la mediadef calcola_media(a, b):    totale = somma(a, b)    media = totale / 2    return media# Programma principalerisultato = calcola_media(10, 20)print(f"La media è: {risultato}")
```

Questo approccio permette di costruire programmi organizzati in componenti indipendenti e riutilizzabili.

## **10. Type hints: indicare i tipi dei parametri**

Python permette di indicare il tipo dei parametri e del valore restituito.

Queste indicazioni si chiamano *type hints*.

```
# I parametri sono interi e il risultato è un interodef somma(a: int, b: int) -> int:    return a + brisultato = somma(10, 20)print(risultato)
```

La notazione `-> int` indica il tipo di valore che la funzione dovrebbe restituire.

Attenzione: i type hints non impongono automaticamente a Python di controllare i tipi durante l'esecuzione.

## **11. Esempio completo: gestione delle temperature**

Realizziamo un piccolo programma che utilizza più funzioni per analizzare alcune temperature.

```
# Funzione per calcolare la temperatura mediadef calcola_media(temperature):    totale = sum(temperature)    media = totale / len(temperature)    return media# Funzione per trovare la temperatura massimadef trova_massima(temperature):    return max(temperature)# Funzione per trovare la temperatura minimadef trova_minima(temperature):    return min(temperature)# Funzione per visualizzare il riepilogodef mostra_riepilogo(temperature):    print("ANALISI TEMPERATURE")    print(f"Temperature: {temperature}")    print(f"Media: {calcola_media(temperature):.2f}")    print(f"Massima: {trova_massima(temperature)}")    print(f"Minima: {trova_minima(temperature)}")
```

Output:

```
ANALISI TEMPERATURE
Temperature: [18, 20, 22, 19, 25, 21]
Media: 20.83
Massima: 25
Minima: 18
```

## **12. Esercitazioni pratiche**

**Esercizio 1 – Calcolatrice**

Base

Realizzare quattro funzioni:

- `somma(a, b)`
- `sottrazione(a, b)`
- `moltiplicazione(a, b)`
- `divisione(a, b)`

Ogni funzione deve restituire il risultato con `return`.

**Obiettivo:** comprendere parametri e valori restituiti.

**Esercizio 2 – Analisi dei voti**

Intermedio

Creare un programma che gestisca una lista di voti.

Implementare le seguenti funzioni:

- `calcola_media(voti)`: restituisce la media.
- `trova_massimo(voti)`: restituisce il voto più alto.
- `trova_minimo(voti)`: restituisce il voto più basso.
- `conta_sufficienti(voti)`: conta quanti voti sono almeno pari a 6.

**Obiettivo:** utilizzare funzioni, liste, cicli e condizioni.

**Esercizio 3 – Controllo accessi**

Avanzato

Realizzare un programma che simuli il controllo degli accessi a un sistema informatico.

Definire una funzione:

`verifica_accesso(username, password)`

La funzione deve:

- Ricevere username e password.
- Verificare che corrispondano alle credenziali autorizzate.
- Restituire `True` se l'accesso è consentito.
- Restituire `False` in caso contrario.

Successivamente creare una funzione che analizzi una lista di tentativi di accesso e conti quelli falliti.

**Obiettivo:** applicare le funzioni a uno scenario di cybersecurity.

## **13. Riepilogo: i concetti da ricordare**

| Concetto           | Significato                                   |
| ------------------ | --------------------------------------------- |
| `def`              | Definisce una funzione                        |
| Chiamata           | Esegue una funzione                           |
| Parametro          | Variabile dichiarata nella funzione           |
| Argomento          | Valore passato alla funzione                  |
| `return`           | Restituisce un risultato                      |
| `print()`          | Visualizza informazioni                       |
| Valore predefinito | Valore utilizzato se manca un argomento       |
| Variabile locale   | Variabile definita all'interno della funzione |
| Type hints         | Annotazioni sui tipi attesi                   |

## **14. Verifica dell'apprendimento**

**Quiz – 5 domande**

0/5 risposte

**1. Quale parola chiave si utilizza per definire una funzione?**

function

def

fun

return

**2. Quando viene eseguito il codice di una funzione?**

Quando viene definita

Quando viene richiamata

Quando viene importata Python

Sempre

**3. Qual è la differenza principale tra print() e return?**

Sono equivalenti

print restituisce un valore

return restituisce un valore al chiamante

return visualizza sempre il risultato

**4. Come si indica un parametro con valore predefinito?**

def saluta(nome = 'Luca'):

def saluta(default nome):

def saluta(nome == 'Luca'):

def saluta(nome: 'Luca'):&#x20;

**5. Una funzione può richiamare un'altra funzione?**

No, mai

Solo se è globale

Sì

Solo usando return

Verifica le risposte

