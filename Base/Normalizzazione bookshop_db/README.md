# Normalizzazione bookshop_db

Il presente esercizio ha l'obiettivo di analizzare e normalizzare i dati contenuti nel file [sales_raw.csv](sales_raw.csv), attraverso la progettazione e la realizzazione di un database relazionale in PostgreSQL.

**Dati grezzi**

<img width="1420" height="226" alt="image" src="https://github.com/user-attachments/assets/272a505b-1615-49b6-b6d3-bbc15b42ad82" />

## 1. Diagramma entità-relazione 

Prima di ogni trasformazione è imperativo realizzare il diagramma ER per la definizione di entità, chiavi primarie ed esterne e il tipo di relazione tra le singole tabelle.

<img width="1265" height="1066" alt="image" src="https://github.com/user-attachments/assets/bcf50d51-8ea2-490f-a23f-c31fc9547e4c" />

**Relazioni**
- customer -> sale (1:N)
- staff -> sale (1:N)
- book -> sale (1:N)
- book -> book_genre (1:N)
- book -> book_author (1:N)
- author -> book_author (1:N)
- genre -> book_genre (1:N)

## 2. Normalizzazione
Per via della semplicità del dataset in esame la tabella risulta già in 1NF, in quanto ogni riga è identificabile univocamente tramite sale_id e ogni colonna contiene valori atomici, e in 2NF, poiché essendo la chiave primaria composta da un solo attributo (sale_id) non esistono dipendenze parziali. Per completare il processo di normalizzazione in 3NF ho utilizzato Excel Power Query.

**Step 1**

Caricamento del file: Data -> Get Data -> From File -> From Text/CSV -> [sales_raw.csv](sales_raw.csv) -> Transform Data

**Step 2**

All'interno di Power Query:
1) Ho duplicato la tabella 6 volte e ho rinominato ciascuna tabella come definito nel diagramma ER.
2) Nelle tabelle customer, author, genre, staff e book ho eliminato i campi non inerenti e per le prime 4 ho aggiunto una colonna indice incrementale. Per la tabella book non l'ho ritenuto necessario in quanto ho deciso di utilizzare il codice ISBN come identificatore univoco.
3) Ho utilizzato la funzione Merge Queries per unire la tabella sale con customer e staff sfruttando le colonne in comune e di ciascuna tabella ho mantenuto solo l'id. Per book non è stato necessario in quanto book_isbn è già presente nella tabella sale.

**Esempio con tabella customer**

Per prima cosa ho identificato le colonne appartenenti alle tabelle sale e customer (customer_name, customer_email, customer_city).

Successivamente ho utilizzato la funzione Merge Queries per fare una join tra le due tabelle sfruttando le colonne in comune.

Una volta effettuata la join Power Query mostrerà una nuova colonna. Cliccando sulla doppia freccia in alto a destra ho deselezionato le colonne che non mi interessavano e ho mantenuto esclusivamente l'id.

Risultato

<img width="988" height="129" alt="image" src="https://github.com/user-attachments/assets/f1cbc10f-81d7-43d1-905b-051713d2022c" />

Per la tabella staff il processo è il medesimo.

## 3. Preparazione dei file CSV

Per concludere il processo su Excel ho caricato le tabelle in fogli di lavoro separati e li ho scaricati in formato CSV con un piccolo script Python.

## 4. Creazione delle tabelle e caricamento su PostgreSQL

Per prima cosa ho creato un nuovo database chiamato bookshop_db. Per concludere l'esercizio ho scritto un file SQL contenente le istruzioni SQL per la creazione delle tabelle e le istruzioni psql per il caricamento dei dati.
