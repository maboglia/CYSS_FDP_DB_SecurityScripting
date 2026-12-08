# Python – Approfondimento sulle collezioni

**Durata:** 4 ore – laboratorio guidato  
**Contesto:** ITS System Cybersecurity – Fondamenti di Programmazione, Basi di Dati e Scripting per la Sicurezza  
**Livello:** EQF 5  
**Versione:** Python 3.12

## 1. Obiettivi didattici

Al termine del laboratorio lo studente sarà in grado di:

- scegliere la collezione più adatta in base al tipo di dato e alle operazioni richieste;
- utilizzare liste, tuple, insiemi (`set`) e dizionari (`dict`);
- distinguere mutabilità, ordinamento, duplicati e modalità di accesso;
- combinare collezioni per rappresentare dati strutturati;
- aggregare e contare informazioni con dizionari e con `collections`;
- applicare le collezioni all'analisi di eventi di autenticazione.

Il collegamento con la cybersecurity è centrale: gli eventi raccolti da log e sistemi di monitoraggio diventano più utili quando vengono organizzati, raggruppati e contati.

## 2. Organizzazione delle quattro ore

| Blocco | Durata | Attività |
|---|---:|---|
| 1. Liste e tuple | 55 min | Operazioni, slicing, mutabilità, unpacking |
| 2. Set e dizionari | 65 min | Unicità, operazioni insiemistiche, chiavi e valori |
| 3. Collezioni annidate e aggregazione | 45 min | Liste di dizionari, conteggi, `Counter`, `defaultdict` |
| 4. Laboratorio SOC | 75 min | Analisi di log con liste, tuple, set e dizionari |

---

## 3. Le liste (`list`) – 30 minuti

Una lista è una collezione **ordinata**, **modificabile** e che ammette duplicati. È adatta quando dobbiamo conservare una sequenza di elementi e modificarla nel tempo.

```python
strumenti = ["nmap", "wireshark", "tcpdump", "nmap"]

print(strumenti[0])       # primo elemento
print(strumenti[-1])      # ultimo elemento
print(len(strumenti))     # numero di elementi
```

### 3.1 Modificare una lista

```python
strumenti.append("whois")       # aggiunge in fondo
strumenti.insert(1, "curl")     # inserisce in posizione 1
strumenti.remove("nmap")        # rimuove la prima occorrenza
ultimo = strumenti.pop()        # rimuove e restituisce l'ultimo
```

### 3.2 Slicing: estrarre una porzione

La sintassi generale è `lista[inizio:fine:passo]`. L'indice finale è escluso.

```python
porte = [22, 53, 80, 443, 3306, 8080]

print(porte[0:3])   # [22, 53, 80]
print(porte[:2])    # primi due elementi
print(porte[3:])    # dal quarto elemento in poi
print(porte[::2])   # un elemento ogni due
print(porte[::-1])  # ordine inverso
```

### 3.3 Ordinare e copiare

```python
porte = [443, 22, 8080, 80]

ordinate = sorted(porte)  # crea una nuova lista
porte.sort()              # modifica la lista originale

copia = porte.copy()
```

Attenzione alla differenza tra assegnazione e copia:

```python
originale = ["a", "b"]
riferimento = originale
riferimento.append("c")

print(originale)  # anche originale contiene "c"
```

`riferimento` e `originale` indicano la stessa lista. Per creare una copia indipendente si può usare `copy()`.

**Esempio cybersecurity:** una lista può contenere gli eventi di un log nell'ordine in cui sono stati acquisiti, oppure una sequenza di porte da verificare.

**Script:** `script44_liste_operazioni.py`.

---

## 4. Le tuple (`tuple`) – 25 minuti

Una tupla è una collezione **ordinata** e **non modificabile**. Può contenere duplicati. È utile per rappresentare un record che, una volta creato, non deve essere alterato.

```python
evento = ("2026-12-08", "09:02:15", "192.168.1.20", "admin", "LOGIN_FAIL")

print(evento[2])
print(evento[-1])
```

### 4.1 Unpacking

L'unpacking assegna gli elementi della tupla a variabili distinte.

```python
data, ora, ip, username, tipo_evento = evento

print(f"{username} ha generato {tipo_evento} da {ip}")
```

Il numero di variabili deve corrispondere al numero di elementi, salvo l'uso dell'operatore `*`.

```python
primo, *centrali, ultimo = (10, 20, 30, 40, 50)
print(primo)       # 10
print(centrali)    # [20, 30, 40]
print(ultimo)      # 50
```

### 4.2 Tupla con un solo elemento

```python
valore = ("admin",)  # la virgola è necessaria
```

**Esempio cybersecurity:** una tupla può rappresentare i campi essenziali di un evento già interpretato, evitando modifiche accidentali.

**Script:** `script45_tuple_immutabilita.py`.

---

## 5. Gli insiemi (`set`) – 30 minuti

Un set è una collezione di elementi **univoci**. Non permette duplicati e non si accede agli elementi tramite indice.

```python
ip_osservati = {
    "192.168.1.10",
    "192.168.1.20",
    "192.168.1.10"
}

print(ip_osservati)  # il duplicato viene eliminato
```

### 5.1 Aggiungere e rimuovere elementi

```python
ip_osservati.add("10.0.0.8")
ip_osservati.discard("192.168.1.99")
```

`discard()` non genera errore se l'elemento non esiste. `remove()` invece genera `KeyError`.

### 5.2 Operazioni insiemistiche

Supponiamo di avere gli IP rilevati in due file di log:

```python
log_mattina = {"192.168.1.10", "192.168.1.20", "10.0.0.8"}
log_pomeriggio = {"192.168.1.20", "10.0.0.8", "172.16.0.5"}

print(log_mattina | log_pomeriggio)  # unione
print(log_mattina & log_pomeriggio)  # intersezione
print(log_mattina - log_pomeriggio)  # presenti solo nel primo
print(log_mattina ^ log_pomeriggio)  # presenti in uno solo
```

### 5.3 Eliminare duplicati da una lista

```python
eventi = ["LOGIN_OK", "LOGIN_FAIL", "LOGIN_OK", "LOGOUT"]
tipi_distinti = set(eventi)

print(tipi_distinti)
print(sorted(tipi_distinti))
```

**Esempio cybersecurity:** confrontare gli IP osservati in due finestre temporali, trovare gli indirizzi comuni o individuare quelli comparsi solo in una delle due.

**Script:** `script46_insiemi_set.py`.

---

## 6. I dizionari (`dict`) – 35 minuti

Un dizionario memorizza coppie **chiave-valore**. Le chiavi sono univoche e permettono di recuperare rapidamente il valore associato.

```python
utente = {
    "username": "admin",
    "ip": "192.168.1.20",
    "tentativi_falliti": 3,
    "attivo": True
}

print(utente["username"])
print(utente.get("ruolo", "non specificato"))
```

### 6.1 Inserire, aggiornare e rimuovere

```python
utente["ruolo"] = "administrator"  # nuova chiave
utente["tentativi_falliti"] += 1   # aggiornamento
utente.pop("ruolo")                # rimozione
```

### 6.2 Iterare su un dizionario

```python
for chiave in utente:
    print(chiave)

for valore in utente.values():
    print(valore)

for chiave, valore in utente.items():
    print(f"{chiave}: {valore}")
```

### 6.3 Verificare una chiave

```python
if "ip" in utente:
    print("IP registrato:", utente["ip"])
```

È importante ricordare che `in` verifica la presenza della chiave, non del valore.

**Esempio cybersecurity:** un dizionario può rappresentare un account, associando username, indirizzo IP, ruolo e numero di tentativi falliti.

**Script:** `script47_dizionari.py`.

---

## 7. Collezioni annidate – 20 minuti

Le collezioni possono contenere altre collezioni. Una struttura molto comune è una lista di dizionari: ogni elemento della lista rappresenta un record.

```python
eventi = [
    {"ip": "192.168.1.10", "utente": "mario", "esito": "LOGIN_OK"},
    {"ip": "192.168.1.20", "utente": "admin", "esito": "LOGIN_FAIL"},
    {"ip": "192.168.1.20", "utente": "admin", "esito": "LOGIN_FAIL"}
]

for evento in eventi:
    print(evento["utente"], evento["esito"])
```

Filtrare gli elementi:

```python
fallimenti = [
    evento
    for evento in eventi
    if evento["esito"] == "LOGIN_FAIL"
]

print(f"Eventi falliti: {len(fallimenti)}")
```

Una struttura annidata può rappresentare dati provenienti da JSON o da API, argomento che sarà utile quando si affronteranno l'elaborazione di dati e l'integrazione tra servizi.

**Script:** `script48_collezioni_annidate.py`.

---

## 8. Aggregazione e conteggio – 25 minuti

Un'attività ricorrente nell'analisi dei log è contare quante volte compare un determinato valore.

### 8.1 Conteggio con un dizionario

```python
eventi = ["LOGIN_FAIL", "LOGIN_OK", "LOGIN_FAIL", "LOGIN_FAIL"]

conteggi = {}

for evento in eventi:
    if evento not in conteggi:
        conteggi[evento] = 0

    conteggi[evento] += 1

print(conteggi)
```

### 8.2 Trovare il valore più frequente

```python
fallimenti = {
    "admin": 5,
    "mario": 2,
    "lucia": 1
}

utente_piu_attivo = max(fallimenti, key=fallimenti.get)
print(utente_piu_attivo)
```

### 8.3 Il modulo `collections`

Python mette a disposizione strumenti specializzati per lavorare con le collezioni.

`Counter` conta le occorrenze:

```python
from collections import Counter

eventi = ["LOGIN_FAIL", "LOGIN_OK", "LOGIN_FAIL"]
conteggio = Counter(eventi)

print(conteggio)
print(conteggio.most_common(1))
```

`defaultdict` crea automaticamente un valore iniziale per una chiave non ancora presente:

```python
from collections import defaultdict

eventi_per_ip = defaultdict(list)

eventi_per_ip["192.168.1.20"].append("LOGIN_FAIL")
eventi_per_ip["192.168.1.20"].append("LOGIN_OK")

print(eventi_per_ip)
```

Per approfondire: `Counter` è utile per i conteggi; `defaultdict(list)` per raggruppare elementi; `defaultdict(int)` per contatori incrementali.

**Script:** `script49_aggregazione_dizionari.py` e `script50_collections_counter_defaultdict.py`.

---

## 9. Laboratorio: analisi di eventi di autenticazione – 75 minuti

### Scenario

Un sistema registra gli eventi di autenticazione in un file di testo. L'obiettivo è realizzare un programma che organizzi gli eventi in collezioni Python e produca un riepilogo utile a un primo livello di analisi SOC.

Il file `dati/access.log` contiene righe nel formato:

```text
2026-12-08 09:00:12 192.168.1.10 mario LOGIN_OK
2026-12-08 09:02:15 192.168.1.20 admin LOGIN_FAIL
2026-12-08 09:02:30 192.168.1.20 admin LOGIN_FAIL
2026-12-08 09:02:45 192.168.1.20 admin LOGIN_FAIL
2026-12-08 09:05:10 192.168.1.15 lucia LOGIN_OK
```

### Consegna

Realizzare uno script Python che:

1. legga il file di log;
2. trasformi ogni riga valida in un record;
3. memorizzi gli eventi in una lista;
4. utilizzi una tupla per rappresentare i campi di ciascun evento;
5. utilizzi un set per individuare utenti e IP distinti;
6. utilizzi un dizionario o `Counter` per contare gli eventi;
7. raggruppi gli eventi per indirizzo IP con `defaultdict(list)`;
8. individui gli IP con almeno tre tentativi falliti;
9. produca un report riepilogativo.

### Scomposizione consigliata

- `parsing_riga(riga)`: verifica e interpreta una riga;
- `carica_eventi(percorso)`: legge il file e costruisce la lista;
- `crea_report(eventi)`: calcola le statistiche;
- `main()`: coordina il programma e gestisce gli errori.

### Risultato atteso

Il report deve mostrare:

- numero totale di eventi validi;
- righe scartate;
- accessi riusciti e falliti;
- numero di utenti distinti;
- numero di IP distinti;
- tentativi falliti per utente;
- tentativi falliti per IP;
- IP che superano la soglia definita.

**Script completo di riferimento:** `script51_laboratorio_inventario_eventi.py`.

### Estensioni facoltative

- rendere configurabile la soglia dei tentativi falliti;
- raggruppare gli eventi per username e IP;
- individuare gli IP presenti in due file di log differenti;
- esportare il report in un file di testo;
- ordinare i risultati per frequenza.

---

## 10. Verifica dell'apprendimento

1. Quali caratteristiche distinguono una lista da una tupla?
2. Che cosa significa che una lista è mutabile?
3. Perché un set è utile per eliminare i duplicati?
4. È possibile accedere a un elemento di un set tramite indice?
5. Qual è la differenza tra `dict[chiave]` e `dict.get(chiave)`?
6. Che cosa restituisce il metodo `items()`?
7. Quando è utile una lista di dizionari?
8. Qual è il vantaggio di `Counter` rispetto a un conteggio manuale?
9. In quale situazione useresti `defaultdict(list)`?
10. Quale collezione sceglieresti per memorizzare gli IP distinti osservati in un log?

## 11. Collegamento con la cybersecurity

Le collezioni sono strumenti fondamentali per trasformare dati grezzi in informazioni utili:

- `list`: sequenze di eventi e risultati;
- `tuple`: record strutturati non modificabili;
- `set`: identificazione di elementi distinti e confronto tra insiemi;
- `dict`: associazione tra identificativi e informazioni;
- `Counter`: conteggio di eventi, errori e indicatori;
- `defaultdict`: raggruppamento di eventi per utente, IP o categoria.

Queste tecniche costituiscono la base per affrontare successivamente dati JSON, API, correlazione di log e automazione di attività di analisi.

## 12. Struttura dei materiali

```text
04-collezioni/
├── README.md
├── dispense/
│   └── scheda-didattica.md
├── codice/
│   ├── script44_liste_operazioni.py
│   ├── script45_tuple_immutabilita.py
│   ├── script46_insiemi_set.py
│   ├── script47_dizionari.py
│   ├── script48_collezioni_annidate.py
│   ├── script49_aggregazione_dizionari.py
│   ├── script50_collections_counter_defaultdict.py
│   └── script51_laboratorio_inventario_eventi.py
└── dati/
    └── access.log
```
