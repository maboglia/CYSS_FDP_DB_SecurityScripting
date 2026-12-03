# **Scheda didattica – Lettura e gestione dei file CSV in Python**

Fondamenti di Programmazione

Python 3.12

Livello EQF 5

**Obiettivo della lezione:** imparare a leggere, caricare, analizzare e gestire file CSV utilizzando Python, applicando funzioni, cicli, condizioni, liste e dizionari.

## **1. Che cos'è un file CSV?**

CSV significa *Comma-Separated Values* (valori separati da delimitatori).

È un formato testuale utilizzato per memorizzare dati organizzati in righe e colonne.

Un esempio di file `studenti.csv`:

```
nome,cognome,eta,voto
Luca,Rossi,21,8
Anna,Bianchi,22,9
Marco,Verdi,20,6
Sara,Neri,21,7
```

Ogni riga rappresenta un record, mentre i valori sono separati da un delimitatore.

I delimitatori più comuni sono:

- Virgola `,`
- Punto e virgola `;`
- Tabulazione

**Come appare il CSV in forma tabellare**

| **Nome** | **Cognome** | **Età** | **Voto** |
| -------- | ----------- | ------- | -------- |
| Luca     | Rossi       | 21      | 8        |
| Anna     | Bianchi     | 22      | 9        |
| Marco    | Verdi       | 20      | 6        |
| Sara     | Neri        | 21      | 7        |

## **2. Preparare l'ambiente di lavoro**

Creiamo una cartella di progetto:

```
progetto_csv/
│
├── main.py
└── studenti.csv
```

Il file CSV deve trovarsi nella stessa cartella dello script Python.

In questo modo possiamo utilizzare un percorso relativo:

```
"studenti.csv"
```

## **3. Aprire un file con open()**

Python mette a disposizione la funzione `open()` per aprire un file.

Sintassi:

```
file = open("studenti.csv", "r")
```

Il parametro `"r"` indica che vogliamo leggere il file (*read*).

Altre modalità:

| Modalità | Significato                         |
| -------- | ----------------------------------- |
| `r`      | Lettura                             |
| `w`      | Scrittura, sovrascrive il contenuto |
| `a`      | Aggiunge contenuto alla fine        |
| `x`      | Crea un nuovo file, se non esiste   |

È buona pratica specificare la codifica:

```
file = open("studenti.csv", "r", encoding="utf-8")
```

## **4. Leggere un file CSV con read()**

Il metodo `read()` legge tutto il contenuto del file.

```
# Apertura del filefile = open("studenti.csv", "r", encoding="utf-8")# Lettura completacontenuto = file.read()# Visualizzazioneprint(contenuto)# Chiusura del filefile.close()
```

**Attenzione:** `read()` restituisce una stringa contenente tutto il testo del file.

## **5. Utilizzare with per aprire i file**

Un metodo migliore è utilizzare `with`.

Questo costrutto chiude automaticamente il file quando termina il blocco di istruzioni, anche in caso di errore.

```
# Apertura del file in modalità letturawith open("studenti.csv", "r", encoding="utf-8") as file:    # Legge tutto il contenuto    contenuto = file.read()    print(contenuto)# Il file viene chiuso automaticamente
```



Buona pratica

&#x20;Utilizzare sempre `with open()` quando si lavora con i file.



## **6. Leggere il file riga per riga**

Possiamo utilizzare un ciclo `for` per leggere il file.

```
# Apertura del filewith open("studenti.csv", "r", encoding="utf-8") as file:    # Legge una riga alla volta    for riga in file:        print(riga)
```

Possiamo eliminare il carattere di nuova riga `\n` utilizzando `strip()`.

```
with open("studenti.csv", "r", encoding="utf-8") as file:    for riga in file:        # Rimuove spazi e caratteri di fine riga        riga = riga.strip()        print(riga)
```

## **7. Utilizzare il modulo csv**

Python dispone di un modulo standard chiamato `csv`, specifico per la gestione dei file CSV.

Non occorre installarlo: è già incluso in Python.

Prima dobbiamo importarlo:

```
import csv
```

Utilizziamo `csv.reader()` per leggere i dati.

```
import csv# Apertura del file CSVwith open("studenti.csv", "r", encoding="utf-8") as file:    # Crea un lettore CSV    lettore = csv.reader(file)    # Legge le righe    for riga in lettore:        print(riga)
```

Output:

```
['nome', 'cognome', 'eta', 'voto']
['Luca', 'Rossi', '21', '8']
['Anna', 'Bianchi', '22', '9']
['Marco', 'Verdi', '20', '6']
['Sara', 'Neri', '21', '7']
```

**Osservazione importante:** ogni riga viene restituita come una lista di stringhe.

Quindi, anche se nel CSV abbiamo il valore `21`, Python lo legge come stringa e non come numero intero.

## **8. Gestire l'intestazione con next()**

La prima riga del CSV contiene spesso i nomi delle colonne.

Possiamo leggerla separatamente utilizzando `next()`.

```
import csvwith open("studenti.csv", "r", encoding="utf-8") as file:    lettore = csv.reader(file)    # Legge e salta l'intestazione    intestazione = next(lettore)    print("Colonne:", intestazione)    # Legge i dati    for riga in lettore:        print(riga)
```

## **9. Utilizzare csv.DictReader()**

Un metodo ancora più comodo consiste nell'utilizzare `DictReader()`.

In questo caso ogni record viene rappresentato come un dizionario.

Le chiavi corrispondono ai nomi delle colonne.

```
import csvwith open("studenti.csv", "r", encoding="utf-8") as file:    # Legge il CSV come dizionario    lettore = csv.DictReader(file)    for studente in lettore:        print(studente["nome"])        print(studente["cognome"])        print(studente["voto"])
```

Output:

```
Luca
Rossi
8
Anna
Bianchi
9
Marco
Verdi
6
Sara
Neri
7
```

Questo approccio è particolarmente utile quando lavoriamo con molte colonne.

## **10. Convertire i dati nei tipi corretti**

I dati letti da un CSV sono generalmente stringhe.

Per effettuare calcoli dobbiamo convertirli.

```
import csvwith open("studenti.csv", "r", encoding="utf-8") as file:    lettore = csv.DictReader(file)    for studente in lettore:        # Conversione delle stringhe in numeri        eta = int(studente["eta"])        voto = int(studente["voto"])        print(f"{studente['nome']}: età {eta}, voto {voto}")
```

Conversioni principali:

| Funzione  | Conversione     |
| --------- | --------------- |
| `int()`   | Numero intero   |
| `float()` | Numero decimale |
| `str()`   | Stringa         |
| `bool()`  | Booleano        |

## **11. Esempio completo: analisi dei risultati degli studenti**

Realizziamo un programma che legge un CSV e calcola:

- Numero di studenti.
- Media dei voti.
- Voto massimo.
- Voto minimo.
- Numero di studenti sufficienti.

```
import csv# Funzione che carica gli studenti dal CSVdef carica_studenti(nome_file):    studenti = []    with open(nome_file, "r", encoding="utf-8") as file:        lettore = csv.DictReader(file)        for riga in lettore:            # Conversione dei dati            studente = {                "nome": riga["nome"],                "cognome": riga["cognome"],                "eta": int(riga["eta"]),                "voto": int(riga["voto"])            }            studenti.append(studente)    return studenti# Calcola la media dei votidef calcola_media(studenti):    totale = 0    for studente in studenti:        totale += studente["voto"]    return totale / len(studenti)
```

## **12. Gestire gli errori**

Quando lavoriamo con file esterni dobbiamo considerare che potrebbero non esistere oppure contenere dati non validi.

Possiamo utilizzare `try` ed `except`.

```
import csvtry:    with open("studenti.csv", "r", encoding="utf-8") as file:        lettore = csv.DictReader(file)        for studente in lettore:            print(studente["nome"])except FileNotFoundError:    print("Errore: il file non esiste!")except PermissionError:    print("Errore: permessi insufficienti!")except KeyError as errore:    print(f"Errore: colonna mancante {errore}")
```

Altri errori da considerare:

- `ValueError`: conversione numerica non riuscita.
- `ZeroDivisionError`: divisione per zero.
- `UnicodeDecodeError`: problema di decodifica del testo.

## **13. CSV con separatore punto e virgola**

In Italia i file esportati da Excel utilizzano frequentemente il punto e virgola come separatore.

Esempio:

```
nome;cognome;eta;voto
Luca;Rossi;21;8
Anna;Bianchi;22;9
```

Per leggerlo dobbiamo specificare il delimitatore:

```
import csvwith open("studenti.csv", "r", encoding="utf-8") as file:    lettore = csv.DictReader(file, delimiter=";")    for studente in lettore:        print(studente["nome"])
```

## **14. Esercitazioni pratiche**

**Esercizio 1 – Lettura di un CSV**

Base

Creare un file `prodotti.csv`:

```
codice,prodotto,prezzo
101,Mouse,15.50
102,Tastiera,29.90
103,Monitor,159.90
104,Webcam,45.00
```

Realizzare uno script che:

1. Apre il file.
2. Legge tutti i prodotti.
3. Visualizza codice, nome e prezzo.
4. Converte il prezzo in `float`.

**Esercizio 2 – Analisi dei prodotti**

Intermedio

Partendo dal file precedente, realizzare le seguenti funzioni:

- `carica_prodotti(nome_file)`: carica i prodotti in una lista.
- `calcola_valore_totale(prodotti)`: calcola la somma dei prezzi.
- `trova_prodotto_costoso(prodotti)`: restituisce il prodotto più costoso.
- `filtra_prodotti(prodotti, prezzo_massimo)`: restituisce i prodotti sotto una determinata soglia.

**Esercizio 3 – Analisi dei tentativi di accesso**

Avanzato – Cybersecurity

Creare un file `accessi.csv`:

```
username,ip,esito
admin,192.168.1.10,OK
mario,192.168.1.20,FAIL
admin,192.168.1.15,FAIL
luca,192.168.1.30,OK
mario,192.168.1.20,FAIL
```

Realizzare un programma che:

1. Carichi i dati dal CSV.
2. Conti il numero totale di accessi.
3. Conti gli accessi riusciti.
4. Conti gli accessi falliti.
5. Individui gli username con almeno due tentativi falliti.
6. Visualizzi gli indirizzi IP associati ai tentativi falliti.

**Obiettivo:** simulare una prima analisi di un log di autenticazione.

## **15. Riepilogo dei comandi**

| Comando            | Funzione                             |
| ------------------ | ------------------------------------ |
| `open()`           | Apre un file                         |
| `with`             | Gestisce automaticamente la chiusura |
| `read()`           | Legge tutto il contenuto             |
| `csv.reader()`     | Legge il CSV come liste              |
| `csv.DictReader()` | Legge il CSV come dizionari          |
| `next()`           | Legge il record successivo           |
| `strip()`          | Rimuove spazi e caratteri esterni    |
| `int()`            | Converte in intero                   |
| `float()`          | Converte in decimale                 |
| `try/except`       | Gestisce gli errori                  |

## **16. Approfondimento: CSV e cybersecurity**

I file CSV sono molto utilizzati in ambito informatico e cybersecurity per memorizzare ed elaborare:

- Log di autenticazione.
- Elenchi di utenti.
- Risultati di scansioni di rete.
- Inventari di dispositivi.
- Segnalazioni di eventi di sicurezza.
- Risultati di attività di monitoraggio.

Un CSV può quindi essere il punto di partenza per costruire strumenti di analisi automatizzata.

