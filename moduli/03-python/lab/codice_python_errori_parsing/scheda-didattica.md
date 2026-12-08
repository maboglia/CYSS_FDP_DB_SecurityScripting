# Python – Gestione degli errori e parsing dei dati

**Durata:** 4 ore – laboratorio guidato  
**Contesto:** Fondamenti di Programmazione, Basi di Dati e Scripting per la Sicurezza  
**Livello:** ITS – EQF 5  
**Versione Python:** 3.12

## 1. Obiettivi didattici

Al termine dell'attività lo studente sarà in grado di:

- distinguere gli errori sintattici dagli errori che si verificano durante l'esecuzione;
- gestire le eccezioni più comuni e validare gli input;
- leggere e scrivere file di testo in modo sicuro;
- costruire e verificare percorsi con `pathlib`;
- manipolare stringhe ed estrarre campi da righe strutturate;
- utilizzare espressioni regolari semplici;
- leggere un file di log e produrre statistiche elementari sugli eventi di autenticazione.

Il filo conduttore è il passaggio da dati testuali grezzi a informazioni strutturate che possano essere utilizzate per un'analisi di sicurezza.

## 2. Organizzazione delle quattro ore

| Blocco | Durata | Attività |
|---|---:|---|
| 1. Gestione delle eccezioni | 45 min | Errori, `try/except`, validazione e calcolatrice robusta |
| 2. File e percorsi | 45 min | `with open()`, lettura/scrittura, `pathlib` |
| 3. Stringhe e parsing | 75 min | Metodi delle stringhe, estrazione campi, regex |
| 4. Laboratorio sui log | 75 min | Parsing, conteggi, tentativi ripetuti e report |

---

## 3. Gestione delle eccezioni – 45 minuti

### 3.1 Errore sintattico ed errore a runtime

Un **errore sintattico** impedisce al programma di essere interpretato correttamente: per esempio, una parentesi non chiusa o i due punti mancanti dopo un `if`.

```python
# ERRORE SINTATTICO: manca il carattere :
if eta >= 18
    print("Maggiorenne")
```

Un **errore a runtime** si verifica invece durante l'esecuzione di un programma sintatticamente valido.

```python
numero = int("ciao")  # ValueError durante l'esecuzione
```

La distinzione è importante: `try/except` permette di gestire eccezioni che si verificano durante l'esecuzione, ma non corregge gli errori sintattici.

### 3.2 Struttura `try/except/else/finally`

- `try`: contiene le istruzioni che potrebbero generare un'eccezione;
- `except`: intercetta e gestisce una o più eccezioni;
- `else`: viene eseguito solo se il blocco `try` termina senza eccezioni;
- `finally`: viene eseguito comunque, sia in caso di successo sia in caso di errore.

```python
try:
    valore = int(input("Inserisci un numero intero: "))
    risultato = 100 / valore

except ValueError:
    print("Devi inserire un numero intero.")

except ZeroDivisionError:
    print("Il valore zero non è ammesso.")

else:
    print(f"Risultato: {risultato}")

finally:
    print("Fine dell'elaborazione.")
```

### 3.3 Eccezioni comuni

| Eccezione | Quando può verificarsi | Esempio |
|---|---|---|
| `ValueError` | Il tipo è convertibile, ma il valore non è valido | `int("abc")` |
| `TypeError` | Un'operazione usa tipi incompatibili | `"10" + 5` |
| `ZeroDivisionError` | Divisione per zero | `10 / 0` |
| `FileNotFoundError` | Il file richiesto non esiste | apertura di `inesistente.txt` |

Esempio di gestione di `TypeError`:

```python
numero = 10
testo = "5"

try:
    print(numero + testo)
except TypeError as errore:
    print(f"Operazione non valida: {errore}")
```

È buona pratica intercettare eccezioni specifiche. Un `except Exception` generico può essere utile in alcuni punti di un'applicazione, ma durante l'apprendimento rischia di nascondere la causa reale del problema.

### 3.4 Gestire input non validi

Non bisogna presumere che l'utente inserisca sempre il dato atteso. La conversione deve essere protetta e, se necessario, ripetuta.

```python
while True:
    testo = input("Età: ")

    try:
        eta = int(testo)
        if eta < 0:
            print("L'età non può essere negativa.")
            continue
        break
    except ValueError:
        print("Inserisci un numero intero.")

print(f"Età registrata: {eta}")
```

**Esercizio guidato – Rendere robusta la calcolatrice**

Partire dalla calcolatrice sviluppata nelle lezioni precedenti e:

1. proteggere la conversione degli input;
2. verificare che l'operatore sia uno tra `+`, `-`, `*`, `/`;
3. impedire la divisione per zero;
4. mostrare messaggi comprensibili senza interrompere bruscamente il programma.

**Script:** `09-gestione-eccezioni.py` e `10-input-validazione.py`.

---

## 4. Gestione dei file e dei percorsi – 45 minuti

### 4.1 Apertura e chiusura dei file

La funzione `open()` apre un file e restituisce un oggetto che permette di leggerlo o modificarlo.

Modalità più comuni:

| Modalità | Significato |
|---|---|
| `"r"` | Lettura; il file deve esistere |
| `"w"` | Scrittura; crea o sovrascrive il file |
| `"a"` | Aggiunta in fondo al file |
| `"x"` | Creazione; genera errore se il file esiste già |

Esempio tradizionale, da conoscere ma non preferire:

```python
file = open("appunti.txt", "r", encoding="utf-8")
contenuto = file.read()
file.close()
```

Se si verifica un errore prima di `close()`, la chiusura potrebbe non essere eseguita.

### 4.2 Il costrutto `with open()`

Il costrutto `with` gestisce automaticamente la chiusura del file al termine del blocco, anche se si verifica un'eccezione.

```python
with open("appunti.txt", "r", encoding="utf-8") as file:
    contenuto = file.read()
    print(contenuto)
```

Metodi utili:

```python
with open("appunti.txt", "r", encoding="utf-8") as file:
    testo_completo = file.read()       # tutto il contenuto

with open("appunti.txt", "r", encoding="utf-8") as file:
    prima_riga = file.readline()       # una riga

with open("appunti.txt", "r", encoding="utf-8") as file:
    for riga in file:                  # una riga alla volta
        print(riga.strip())
```

Per file di log anche grandi, la lettura riga per riga è generalmente preferibile a `read()`, perché evita di caricare tutto il contenuto in memoria.

### 4.3 Scrittura di un file

```python
with open("report.txt", "w", encoding="utf-8") as file:
    file.write("Analisi completata\n")
    file.write("Eventi analizzati: 25\n")
```

Attenzione: la modalità `"w"` sovrascrive il contenuto precedente. Per aggiungere testo senza cancellare quello già presente si usa `"a"`.

### 4.4 Gestire errori durante la lettura

```python
try:
    with open("access.log", "r", encoding="utf-8") as file:
        for riga in file:
            print(riga.strip())

except FileNotFoundError:
    print("Il file di log non è stato trovato.")
except PermissionError:
    print("Non hai i permessi necessari per leggere il file.")
except OSError as errore:
    print(f"Errore di sistema durante l'accesso al file: {errore}")
```

### 4.5 Gestione dei percorsi con `pathlib`

I percorsi dei file cambiano tra sistemi operativi. `pathlib` permette di rappresentarli in modo più portabile.

```python
from pathlib import Path

cartella = Path.cwd()
percorso = cartella / "dati" / "access.log"

print(percorso)
print(percorso.exists())  # True se il percorso esiste
print(percorso.is_file()) # True se è un file
print(percorso.parent)    # cartella che contiene il file
print(percorso.name)      # nome del file
```

Verificare prima di leggere:

```python
if percorso.exists() and percorso.is_file():
    contenuto = percorso.read_text(encoding="utf-8")
else:
    print("File non disponibile.")
```

`Path(__file__).parent` è particolarmente utile negli script: individua la cartella in cui si trova il file Python, indipendentemente dalla cartella da cui viene lanciato il comando.

**Esercizio guidato – Lettura di un file di log**

1. costruire il percorso del file `dati/access.log`;
2. verificare che esista;
3. leggerlo una riga alla volta;
4. gestire il caso in cui il file manchi o non sia accessibile.

**Script:** `11-lettura-scrittura-file.py` e `12-percorsi-pathlib.py`.

---

## 5. Stringhe e parsing – 75 minuti

Il **parsing** consiste nell'analizzare una sequenza di caratteri per riconoscere ed estrarre informazioni secondo una struttura o un formato.

Consideriamo questa riga:

```text
2026-12-08 09:02:15 192.168.1.20 admin LOGIN_FAIL
```

Possiamo interpretarla come cinque campi: data, ora, indirizzo IP, username, tipo di evento.

### 5.1 `strip()`

Rimuove gli spazi e i caratteri di a capo all'inizio e alla fine di una stringa.

```python
riga = "   admin LOGIN_FAIL\n"
pulita = riga.strip()

print(pulita)  # admin LOGIN_FAIL
```

Varianti: `lstrip()` rimuove solo a sinistra, `rstrip()` solo a destra.

### 5.2 `split()`

Divide una stringa e restituisce una lista.

```python
riga = "2026-12-08 09:02:15 192.168.1.20 admin LOGIN_FAIL"
campi = riga.split()

print(campi)
print(campi[0])  # data
print(campi[2])  # indirizzo IP
print(campi[3])  # username
print(campi[4])  # evento
```

È possibile indicare un separatore:

```python
dati = "mario;192.168.1.10;LOGIN_OK"
campi = dati.split(";")
```

### 5.3 `replace()`

Sostituisce una parte della stringa e restituisce una nuova stringa: non modifica quella originale.

```python
evento = "LOGIN_FAIL"
etichetta = evento.replace("FAIL", "FALLITO")

print(etichetta)  # LOGIN_FALLITO
```

### 5.4 Ricerca di parole e sottostringhe

L'operatore `in` verifica se una sequenza è contenuta in una stringa.

```python
riga = "192.168.1.20 admin LOGIN_FAIL"

if "LOGIN_FAIL" in riga:
    print("Accesso fallito")

if "admin" in riga:
    print("Evento relativo all'utente admin")
```

Per confrontare un campo preciso è però preferibile prima separare la riga: cercare una parola nell'intera stringa può produrre corrispondenze non desiderate.

### 5.5 Estrazione dei campi

```python
riga = "2026-12-08 09:02:15 192.168.1.20 admin LOGIN_FAIL"
campi = riga.strip().split()

if len(campi) == 5:
    data, ora, ip, username, evento = campi
    print(f"Utente: {username}, IP: {ip}, evento: {evento}")
else:
    print("Formato della riga non riconosciuto.")
```

Il controllo del numero di campi è una prima forma di validazione del formato.

### 5.6 Introduzione alle espressioni regolari con `re`

Le espressioni regolari (regular expressions o regex) descrivono pattern testuali. Sono utili per cercare informazioni quando il testo non è separato in campi regolari.

```python
import re

testo = "Accesso da 192.168.1.20 - evento E104"

# Cerca una sequenza che abbia la forma generale di un IPv4.
pattern_ip = r"\b(?:\d{1,3}\.){3}\d{1,3}\b"
risultato = re.findall(pattern_ip, testo)

print(risultato)
```

Elementi del pattern:

| Simbolo | Significato |
|---|---|
| `\d` | Una cifra |
| `\d+` | Una o più cifre |
| `\d{3}` | Esattamente tre cifre |
| `.` | Qualsiasi carattere (per il punto letterale si usa `\.`) |
| `[...]` | Uno dei caratteri indicati |
| `(...)` | Gruppo |
| `\b` | Confine di parola |
| `^` | Inizio della stringa |
| `$` | Fine della stringa |

Funzioni essenziali:

```python
re.search(pattern, testo)     # prima corrispondenza
re.findall(pattern, testo)    # lista di tutte le corrispondenze
re.finditer(pattern, testo)   # iteratore di corrispondenze
re.match(pattern, testo)      # verifica dall'inizio della stringa
```

Esempio per trovare codici evento come `E104` o `E205`:

```python
import re

testo = "Evento E104; evento E205; evento non classificato"
codici = re.findall(r"\bE\d{3}\b", testo)

print(codici)  # ['E104', 'E205']
```

**Nota importante sulla sicurezza:** il pattern IPv4 mostrato è volutamente introduttivo. Controlla la forma a quattro gruppi numerici, ma non garantisce che ogni gruppo sia compreso tra 0 e 255. Per validazioni rigorose occorre un controllo aggiuntivo, ad esempio con il modulo `ipaddress`.

**Esercizio guidato – Parsing di righe simulate**

Dato un insieme di righe:

1. rimuovere gli spazi superflui;
2. dividere i campi;
3. controllare che il numero di campi sia corretto;
4. estrarre username, IP ed evento;
5. usare una regex per individuare gli indirizzi IP e i codici evento.

**Script:** `13-stringhe-e-parsing.py` e `14-espressioni-regolari.py`.

---

## 6. Laboratorio: analisi di un log di autenticazione – 75 minuti

### 6.1 Scenario

Un sistema registra gli eventi di autenticazione in un file di testo. Il compito è realizzare un piccolo programma che individui accessi riusciti, accessi falliti e possibili ripetizioni anomale.

File di esempio `access.log`:

```text
2026-12-08 09:00:12 192.168.1.10 mario LOGIN_OK
2026-12-08 09:02:15 192.168.1.20 admin LOGIN_FAIL
2026-12-08 09:02:30 192.168.1.20 admin LOGIN_FAIL
2026-12-08 09:02:45 192.168.1.20 admin LOGIN_FAIL
2026-12-08 09:05:10 192.168.1.15 lucia LOGIN_OK
```

Ogni riga contiene:

| Campo | Esempio | Descrizione |
|---|---|---|
| Data | `2026-12-08` | Giorno dell'evento |
| Ora | `09:02:15` | Ora dell'evento |
| IP | `192.168.1.20` | Indirizzo sorgente |
| Username | `admin` | Account utilizzato |
| Evento | `LOGIN_FAIL` | Esito dell'autenticazione |

### 6.2 Consegna agli studenti

Realizzare uno script Python che:

1. legga il file di log;
2. analizzi ogni riga e scarti quelle non conformi al formato;
3. identifichi gli eventi `LOGIN_OK` e `LOGIN_FAIL`;
4. conti gli accessi riusciti e quelli falliti;
5. estragga username e indirizzi IP;
6. individui gli utenti con più tentativi falliti;
7. individui gli IP con almeno tre tentativi falliti;
8. visualizzi un riepilogo finale.

### 6.3 Scomposizione del problema

Prima di scrivere il programma completo, dividere il lavoro in funzioni:

- `analizza_riga(riga)`: verifica il formato e restituisce un record;
- `carica_eventi(percorso)`: legge il file e raccoglie i record validi;
- `genera_report(eventi)`: calcola conteggi e aggregazioni;
- `main()`: coordina le operazioni e gestisce gli errori di accesso al file.

Questa scomposizione introduce una pratica importante: separare la lettura dei dati, la loro interpretazione e l'elaborazione statistica.

### 6.4 Risultato atteso

Con il file di esempio fornito nel pacchetto, il report deve indicare:

- numero totale di eventi validi;
- numero di `LOGIN_OK`;
- numero di `LOGIN_FAIL`;
- righe non valide o ignorate;
- tentativi falliti per username;
- tentativi falliti per indirizzo IP;
- IP che superano la soglia di tre tentativi falliti.

Il programma didattico individua indicatori che meritano un approfondimento, ma non determina automaticamente che sia in corso un attacco. Una soglia è una regola di rilevazione da contestualizzare.

### 6.5 Estensioni facoltative

Per gli studenti che terminano prima:

- rendere configurabile la soglia dei tentativi falliti;
- salvare il riepilogo in `report.txt`;
- mostrare gli IP ordinati dal più al meno frequente;
- gestire righe vuote e righe malformate;
- aggiungere il conteggio dei tentativi falliti per coppia username/IP.

**Script:** `15-lettura-parsing-log.py` e `16-analisi-statistiche-log.py`.

---

## 7. Struttura dei materiali

```text
blocco_python_errori_parsing/
├── scheda-didattica.md
├── script/
│   ├── 09-gestione-eccezioni.py
│   ├── 10-input-validazione.py
│   ├── 11-lettura-scrittura-file.py
│   ├── 12-percorsi-pathlib.py
│   ├── 13-stringhe-e-parsing.py
│   ├── 14-espressioni-regolari.py
│   ├── 15-lettura-parsing-log.py
│   └── 16-analisi-statistiche-log.py
└── dati/
    └── access.log
```

La numerazione prosegue dagli otto script già presenti nel repository. Gli script `15` e `16` leggono il file di esempio dalla cartella `dati`, usando un percorso costruito a partire dalla posizione del file Python.

## 8. Verifica dell'apprendimento

Al termine del laboratorio lo studente dovrebbe saper rispondere a queste domande:

1. Qual è la differenza tra un errore sintattico e un'eccezione?
2. Quando vengono eseguiti `else` e `finally`?
3. Perché è preferibile usare `with open()`?
4. A cosa serve `Path.exists()`?
5. Che differenza c'è tra `strip()` e `split()`?
6. Quando può essere utile una regex invece di `split()`?
7. Perché è necessario verificare il formato di una riga di log prima di elaborarla?
8. Perché un numero elevato di login falliti è un indicatore da investigare, ma non una prova certa di compromissione?

## 9. Collegamento con la cybersecurity

Questa attività rappresenta un primo esempio di automazione utile in un contesto SOC:

- acquisizione di dati da file;
- normalizzazione e validazione di eventi;
- estrazione di campi significativi;
- aggregazione e conteggio;
- individuazione di comportamenti che superano una soglia;
- produzione di un report leggibile.

Il passaggio successivo sarà applicare gli stessi principi a log più realistici e strutturati, integrando timestamp, livelli di severità, sorgenti differenti e ulteriori indicatori di sicurezza.
