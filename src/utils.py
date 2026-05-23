import csv
from pathlib import Path
from datetime import datetime 
import streamlit as st  
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

##rutas para generar procesados

route_iadiza=BASE_DIR/"processed_datasets"/"iadiza.csv"
route_inaturalist=BASE_DIR/"processed_datasets"/"inaturalist.csv"
route_xeno=BASE_DIR/"processed_datasets"/"xeno.csv"



def temporal_coverage_summary(route, delim, enc):
    """
    Computes the temporal coverage of Iadiza dataset by identifying the earliest
    and latest dates present in a specified date column.

    Args:
        route (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        enc (str): Encoding of the file.

    Returns:
        dict: A dictionary containing the minimum and maximum dates found in the dataset.
    """
    min_date = None
    max_date = None
    with open(route, encoding=enc) as file:
        reader = csv.DictReader(file, delimiter=delim)
        for row in reader:
            date_str = row.get("modified")
            if date_str:
                date_str = date_str.split("T")[0] 
                try:
                    date = datetime.strptime(date_str, "%Y-%m-%d").date()
                    if min_date is None or date < min_date:
                        min_date = date
                    if max_date is None or date > max_date:
                        max_date = date
                except ValueError:
                    continue

    return {"min_date": min_date, "max_date": max_date}

def generate_output_name(input_path):
    """
    Generates a new file name based on the original one,
    adding '_filtered' before the extension.
    """
    
    input_path = Path(input_path)
    name = input_path.name 

    if "." in name:
         base,extension = name.split(".", 1)
         new_name = base + "_filtered." + extension 
    else:
         new_name = name + "_filtered"
    
    return new_name


def ret_first_record(route, delim, enc):
    """
    Reads the first record of a file and returns it as a list of values.

    Args:
        route (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        enc (str): Encoding of the file.
    Returns:
        list: The first record of the file as a list of values.
    """
    with open(route, encoding=enc) as file:
        reader = csv.reader(file, delimiter=delim)
        next(reader) 
        first_record = next(reader)
    return first_record

def ret_first_dictrecord(route, delim, enc):
    """
    Reads the first record of a file and returns it as a dictionary.

    Args:
        route (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        enc (str): Encoding of the file.
    Returns:
        dict: The first record of the file as a dictionary.
    """
    with open(route, encoding=enc) as file:
        reader = csv.DictReader(file, delimiter=delim)
        next(reader) 
        first_dictrecord = next(reader)
    return first_dictrecord
    
def ret_first_date(route, delim, enc):
    """
    Reads the first record of a file and returns the value of the date column.
    Args:
        route (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        enc (str): Encoding of the file.
    Returns:
        str: The value of the date column in the first record.
    """
    with open(route, encoding=enc) as file:
        reader = csv.DictReader(file, delimiter=delim)
        first_record = next(reader)
        date = first_record.get("modified") or first_record.get("eventDate")
        date_final = date.split("T")[0] if date else None
        return date_final

def ret_first_countrycode(route, delim, enc):
    """
    Reads the first record of a file and returns the value of the country code column.
    Args:
        route (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        enc (str): Encoding of the file.
    Returns:
        str: The value of the country code column in the first record.
    """
    with open(route, encoding=enc) as file:
        reader = csv.DictReader(file, delimiter=delim)
        first_record = next(reader)
        countrycode = first_record.get("countryCode")
        return countrycode
    
def ret_coordinateuncertaintyinmeters_column(route, delim, enc):
    """
    Reads the header of a file and returns the number of column that contains
    the coordinate uncertainty in meters.

    Args:
        route (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        enc (str): Encoding of the file.

    Returns:
        int: The number of column that contains the coordinate uncertainty in meters.
    """
    with open(route, encoding=enc) as file:
        reader = csv.reader(file, delimiter=delim)
        header = next(reader)
        for i, column in enumerate(header):
            if column == "coordinateUncertaintyInMeters":
                return i

def choose_dataset():
    """
    Displays a dataset selector and returns the selected dataset information.

    The function allows the user to choose one dataset from a predefined
    collection and retrieves its corresponding file route, delimiter,
    and encoding configuration.

    Returns:
        tuple: A tuple containing:
            - dataset_name (str): Name of the selected dataset.
            - file_route (Path): Path to the selected dataset file.
            - delimiter (str): Delimiter used in the dataset file.
            - ENCODING (str): Encoding used to read the dataset file.
    """
    #PRIMERO ELEGIR DENTRO DE QUÉ DATASET BUSCAR
    BASE_DIR = Path(__file__).resolve().parent.parent

    ENCODING = "utf-8"
    DATASETS = {
        "Iadiza" : {
            "file_route" : BASE_DIR  / "raw_datasets" / "Colección Ornitológica del IADIZA-CCT CONICET Mendoza IADIZA-COI" / "occurrence.txt",
            "delimiter" : "\t"
        },
        "Inaturalist" : {
            "file_route" : BASE_DIR / "raw_datasets" / "inaturalist-filtered" / "observations.csv",
            "delimiter" : ","
        },
        "Xeno-canto" : {
            "file_route" : BASE_DIR / "raw_datasets" / "xeno-canto-bird-sounds-filtered" / "Occurrence.txt",
            "delimiter" : ","
        }   
    }

    dataset_name = st.selectbox("Elige el dataset: ", DATASETS.keys())
    file_route = DATASETS[dataset_name]["file_route"]
    delimiter = DATASETS[dataset_name]["delimiter"]
    return dataset_name,file_route,delimiter,ENCODING






def get_path_delim(name_dataset):
    """
Returns the path and delimiter associated with the selected
dataset if the processed file exists.

Args:
    name_dataset (str): Dataset selected by the user.

Returns:
    tuple[Path | None, str | None]:
        - Path of the processed dataset file.
        - Dataset delimiter.
        
        Returns (None, None) if the file does not exist.
"""
    
      
     
     
    dic_dataset={
    "Iadiza":{"path":route_iadiza,"delim":"\t"},
    "Inaturalist":{"path":route_inaturalist,"delim":","},
    "Xeno-canto":{"path":route_xeno,"delim":","}

 }

    if dic_dataset[name_dataset]["path"].exists():
       return dic_dataset[name_dataset]["path"],dic_dataset[name_dataset]["delim"]
    return None,None

def generate_dataframe(name_dataset):
    """
    Generates a pandas DataFrame from the selected dataset.

    Args:
        name_dataset (str): Dataset selected by the user.

    Returns:
        DataFrame | None: Generated DataFrame if the dataset
        exists, otherwise None.
    """

    route,delim=get_path_delim(name_dataset)

    if route != None:

        df = pd.read_csv(route,encoding="utf-8",delimiter=delim)

        return df

    return None

