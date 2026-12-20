import glob 
import pandas as pd 
import xml.etree.ElementTree as ET 
from datetime import datetime

log_file = "log_file.txt"
target_file = "transformed_data.csv"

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
                                                        }])])
    return dataframe

def extract():
    extracted_data = pd.DataFrame(columns=["car_model", "year_of_manufacture", "price", "fuel"])

    for csvfile in glob.glob("*.csv"):
        if csvfile != target_file:
            extracted_data = pd.concat([extracted_data, extract_from_csv(csvfile)])

    for jsonfile in glob.glob("*.json"):
        extracted_data = pd.concat([extracted_data, extract_from_json(jsonfile)])

    for xmlfile in glob.glob("*.xml"):
        extracted_data = pd.concat([extracted_data, extract_from_xml(xmlfile)])

    return extracted_data

def transform(data):
    """Rounds prices to 2 decimal places"""
    data["price"] = round(data.price, 2)

    return data

def load_data(target_file, transformed_data):
    transformed_data.to_csv(target_file)

def log_progress(message):
    timestamp_format = r'%Y-%h-%d-%H:%M:%S' # Year-Monthname-Day-Hour-Minute-Second 
    now = datetime.now() # get current timestamp 
    timestamp = now.strftime(timestamp_format) 
    with open(log_file,"a") as f: 
        f.write(timestamp + ',' + message + '\n')

# Registra l'inizializzazione del processo ETL
log_progress("Processo ETL iniziato") 

log_progress("Fase di estrazione iniziata")
extracted_data = extract()

log_progress("Fase di estrazione completata")

log_progress("Fase di trasformazione iniziata")
transformed_data = transform(extracted_data)

log_progress("Fase di trasformazione completata")

log_progress("Fase di caricamento iniziata")
load_data(target_file, transformed_data)

log_progress("Fase di caricamento completata")

log_progress("Processo ETL completato")
