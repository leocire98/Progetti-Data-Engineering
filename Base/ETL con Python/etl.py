import glob 
import pandas as pd 
import xml.etree.ElementTree as ET 
from datetime import datetime

log_file = "log_file.txt"
target_file = "transformed_data.csv"

# Funzioni per il caricamento dei dati in un dataframe
def extract_from_csv(file_to_process):
    dataframe = pd.read_csv(file_to_process)
    return dataframe

def extract_from_json(file_to_process):
    dataframe = pd.read_json(file_to_process, lines=True)
    return dataframe

def extract_from_xml(file_to_process):
    dataframe = pd.DataFrame(columns=["car_model", "year_of_manufacture", "price", "fuel"])
    tree = ET.parse(file_to_process)
    root = tree.getroot()
    for row in root:
        model = row.find("car_model").text
        year = int(row.find("year_of_manufacture").text)
        price = float(row.find("price").text)
        fuel = row.find("fuel").text
        dataframe = pd.concat([dataframe, pd.DataFrame([{
                                                        "car_model": model, 
                                                        "year_of_manufacture": year,
                                                        "price": price,
                                                        "fuel": fuel
                                                        }])], ignore_index=True)
    return dataframe

# Estrazione
def extract():
    extracted_data = pd.DataFrame(columns=["car_model", "year_of_manufacture", "price", "fuel"])

    # Elaborazione dei file csv tranne il file target
    for csvfile in glob.glob("*.csv"):
        if csvfile != target_file: # Controlla che il file non sia il file target
            extracted_data = pd.concat([extracted_data, extract_from_csv(csvfile)], ignore_index=True)

    # Elaborazione dei file json
    for jsonfile in glob.glob("*.json"):
        extracted_data = pd.concat([extracted_data, extract_from_json(jsonfile)], ignore_index=True)

    # Elaborazione dei file xml
    for xmlfile in glob.glob("*.xml"):
        extracted_data = pd.concat([extracted_data, extract_from_xml(xmlfile)], ignore_index=True)

    return extracted_data

# Trasformazione
def transform(data):
    """Arrotonda i prezzi a due cifre decimali"""
    data["price"] = round(data.price, 2)

    return data

# Caricamento
def load_data(target_file, transformed_data):
    transformed_data.to_csv(target_file)

# Registrazione nel file_log
def log_progress(message):
    timestamp_format = r'%Y-%h-%d-%H:%M:%S' # Anno-NomeDelMese-Giorno-Ora-Minuto-Secondo 
    now = datetime.now() # Prende il timestamp attuale 
    timestamp = now.strftime(timestamp_format) # Applica il formato 
    with open(log_file,"a") as f: 
        f.write(timestamp + ',' + message + '\n')

# Registra l'inizializzazione del processo ETL
log_progress("Processo ETL iniziato") 

# Registra l'inizio della fase di estrazione
log_progress("Fase di estrazione iniziata")
extracted_data = extract()

# Registra la fine della fase di estrazione
log_progress("Fase di estrazione completata")

# Registra l'inizio della fase di trasformazione
log_progress("Fase di trasformazione iniziata")
transformed_data = transform(extracted_data)

# Registra la fine della fase di trasformazione
log_progress("Fase di trasformazione completata")

# Registra l'inizio della fase di caricamento
log_progress("Fase di caricamento iniziata")
load_data(target_file, transformed_data)

# Registra la fine della fase di caricamento
log_progress("Fase di caricamento completata")

# Registra il completamento del processo ETL
log_progress("Processo ETL completato")
