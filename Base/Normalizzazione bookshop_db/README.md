# Normalizzazione del database `bookshop_db`

Il presente esercizio ha l'obiettivo di analizzare e normalizzare i dati contenuti nel file [sales_raw.csv](sales_raw.csv), attraverso la progettazione e la realizzazione di un database relazionale mediante PostgreSQL.

## Dataset originale

<img width="1420" alt="Dataset originale" src="https://github.com/user-attachments/assets/272a505b-1615-49b6-b6d3-bbc15b42ad82" />

## 1. Progettazione del diagramma entità-relazione (ER)

Prima di procedere alla trasformazione dei dati, è necessario progettare un diagramma entità-relazione (ER), al fine di identificare le entità, definire le relative chiavi primarie e chiavi esterne e stabilire le cardinalità delle relazioni tra le tabelle.

<img width="1265" alt="Diagramma entità-relazione" src="https://github.com/user-attachments/assets/bcf50d51-8ea2-490f-a23f-c31fc9547e4c" />

**Relazioni tra le entità:**

- `customer` → `sale` (1:N)
- `staff` → `sale` (1:N)
- `book` → `sale` (1:N)
- `book` → `book_genre` (1:N)
- `book` → `book_author` (1:N)
- `author` → `book_author` (1:N)
- `genre` → `book_genre` (1:N)

## 2. Normalizzazione

Considerata la semplicità del dataset, la tabella originale soddisfa già i requisiti della **Prima Forma Normale (1NF)**, in quanto ogni attributo contiene valori atomici e ogni record è identificabile univocamente attraverso `sale_id`.

La tabella soddisfa inoltre i requisiti della **Seconda Forma Normale (2NF)**, poiché la chiave primaria è costituita da un singolo attributo (`sale_id`), escludendo quindi la possibilità di dipendenze funzionali parziali.

Per raggiungere la **Terza Forma Normale (3NF)** ho utilizzato Excel Power Query, attraverso il quale ho separato le informazioni relative alle diverse entità.

### 2.1 Importazione del dataset

**Step 1 – Caricamento del file**

In Excel, ho importato il dataset attraverso il seguente percorso:

`Data → Get Data → From File → From Text/CSV → sales_raw.csv → Transform Data`

### 2.2 Trasformazione dei dati con Power Query

**Step 2 – Separazione delle entità**

All'interno di Power Query ho eseguito le seguenti operazioni:

1. Ho duplicato la query originale sei volte, rinominando ciascuna query in base alle entità definite nel diagramma ER.
2. Nelle query `customer`, `author`, `genre` e `staff` ho mantenuto esclusivamente gli attributi pertinenti a ciascuna entità e aggiunto una colonna indice incrementale, utilizzata come chiave primaria.
3. Per la tabella `book` ho mantenuto il codice ISBN come identificatore univoco, senza introdurre una colonna indice aggiuntiva.
4. Ho utilizzato la funzione **Merge Queries** per effettuare il join tra la tabella `sale` e le tabelle `customer` e `staff`, sfruttando gli attributi condivisi. Successivamente, ho mantenuto esclusivamente i rispettivi id.
5. Per la tabella `book` non è stato necessario effettuare ulteriori join, poiché l'attributo `book_isbn` era già presente nella tabella `sale`.

### 2.3 Esempio pratico: trasformazione della tabella `customer`

Per illustrare il procedimento, prendo come esempio la separazione dell'entità `customer` dalla tabella originale.

**1. Identificazione degli attributi**

Ho individuato gli attributi appartenenti all'entità `customer`:

- `customer_name`
- `customer_email`
- `customer_city`

**2. Merge Queries**

Ho utilizzato la funzione **Merge Queries** per effettuare un join tra le query `sale` e `customer`, utilizzando gli attributi condivisi come criteri di corrispondenza.

**3. Espansione della tabella**

Una volta completato il join, Power Query ha generato una nuova colonna contenente le informazioni della tabella associata.

Cliccando sull'icona di espansione (doppia freccia) nell'intestazione della nuova colonna, ho deselezionato gli attributi non necessari, mantenendo esclusivamente la chiave identificativa `customer_id`.

**Risultato:**

<img width="988" alt="Risultato del merge della tabella customer" src="https://github.com/user-attachments/assets/f1cbc10f-81d7-43d1-905b-051713d2022c" />

Per la tabella `staff` ho applicato il medesimo procedimento.

## 3. Esportazione e preparazione dei file CSV

Completate le trasformazioni in Power Query, ho caricato ciascuna tabella in un foglio di lavoro Excel separato.

Successivamente, ho utilizzato uno [script Python](main.py) per esportare ogni foglio di lavoro in un file CSV indipendente, ottenendo così i dataset necessari per il popolamento delle singole tabelle del database.

## 4. Creazione delle tabelle e caricamento dei dati in PostgreSQL

Per prima cosa, ho creato un nuovo database denominato `bookshop_db`.

Successivamente, ho predisposto uno [script SQL](main.sql) contenente:

- Le istruzioni DDL (*Data Definition Language*) necessarie alla creazione delle tabelle e alla definizione dei vincoli di integrità referenziale.
- Le istruzioni `\copy` di PostgreSQL, eseguite tramite `psql`, per importare i dati dai rispettivi file CSV nelle tabelle del database.
