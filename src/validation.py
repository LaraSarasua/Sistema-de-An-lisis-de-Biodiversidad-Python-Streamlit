import csv
from pathlib import Path
from datetime import datetime
import reading
import pandas as pd

from numpy import record


LatMax = 12.0

LatMin = -56.0

LonMax = -34.0

LonMin = -81.0

## Punto A

def latitude_longitude_range90(filePath, delim, encod):

    """
    Identifies invalid geographic records in a dataset by checking if coordinates 
    are missing, non-numeric, or outside the standard global range.

    Args:
        filePath (str): Path to the file.
        encod (str): Encoding of the file.
        delim (str): Delimiter used to separate values in the file.

    Returns:
        list: A list of records (dictionaries) that contain invalid or out-of-range 
              latitude and longitude values.
        int: The total count of invalid records identified.
    """
    invalid = []
    #abro el archivo como file
    with open(filePath, encoding=encod) as file:

        #creo el reader como diccionrio
        reader = csv.DictReader(file, delimiter=delim)
        
        #si existen las columnas recorro el reader y guardo los registros donde latitud y longitud sean numericos y esten dentro del rango permitido
        for record in reader:
            try:
                lat = record["decimalLatitude"] 
            except KeyError:
                lat = record["latitudeDecimal"]
            try:                
                lon = record["decimalLongitude"]
            except KeyError:    
                lon = record["longitudeDecimal"]
            if (lat == "") or (lon == ""):
                invalid.append(record)
            else: 
                try:
                    latFloat = float(lat)
                    lonFloat = float(lon)
                    if not ((-90.0 < latFloat < 90.0) and (-180.0 < lonFloat < 180.0)):
                        invalid.append(record)
                except (ValueError, TypeError):
                    invalid.append(record)
    return invalid, len(invalid)





## Punto B

def search_pos (filePath, delim, encod):
    """

    Searches for the positions of latitude and longitude columns in a dataset.

    Args:
        filePath (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        encod (str): Encoding of the file.

    Returns:
        tuple: A tuple containing the positions of the latitude and longitude columns. 
               If a column is not found, its position will be -1.
    """


    with open (filePath, encoding = encod) as file:
        reader = csv.reader(file, delimiter = delim)
        header = next(reader)
        latPos = -1
        lonPos = -1
        for i,key in enumerate(header, start=1):
            if key == "decimalLatitude" or key == "latitudeDecimal":
                latPos = i
            if key == "decimalLongitude" or key == "longitudeDecimal":
                lonPos = i
            if (latPos != -1) and (lonPos != -1):
                break
    return latPos,lonPos


def exist_decimalLatitude_decimalLongitude (record , latPos, lonPos):

    """

    Checks if either latitude or longitude is missing in a record.

    Args:
        record (list): A list representing a single record from the dataset.
        latPos (int): The position of the latitude column in the record.
        lonPos (int): The position of the longitude column in the record.

    Returns:
        bool: True if either latitude or longitude is missing, False otherwise.
    """

    exist = False
    lat = record[latPos]
    lon = record[lonPos]
    if (lat == "") and (lon != ""):
        exist = True
    if (lat != "") and (lon == ""):
        exist = True
    return exist





def is_valid_date(date_val):
    if pd.isna(date_val) or str(date_val).strip() == "":
        return False
        
    try:
        parsed_date = pd.to_datetime(str(date_val).strip())
        year = parsed_date.year
        
        if year < 1000:
            return False

        current_year = datetime.now().year
        if year > current_year:
            return False
            
        return True
        
    except Exception:

        return False



## Punto D

def id_duplicate (filePath, delim, encod):
    """
    Identifies duplicate IDs in a dataset.

    Args:        
        filePath (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        encod (str): Encoding of the file.

    Returns:
        dict: A dictionary where the keys are the duplicated IDs and the values are the counts of how many times each ID is duplicated.
    """
    idList = []
    idDictDuplicated = {}
    with open (filePath, encoding= encod) as file:
        reader = csv.reader(file, delimiter=delim)
        next(reader)
        for record in reader:
            if (record[0] in idList):
                if record[0] not in idDictDuplicated:
                    idDictDuplicated[record[0]] = 0
                idDictDuplicated[record[0]] = idDictDuplicated.get(record[0], 0) + 1
            else:
                idList.append(record[0])
    return idDictDuplicated





## Punto E

def countrycode_validation(countryCode):
    """Validates if a given country code is valid.  
    A valid country code is a two-letter code that consists of only alphabetic characters.

    Args:
        countryCode (str): The country code to validate.

    Returns:
        bool: True if the country code is invalid, False otherwise.
    """
    if pd.isna(countryCode) or str(countryCode).strip() == "":
            return False
            
    try:
            code = str(countryCode).strip()
            
            if len(code) != 2 or not code.isalpha() or code.upper() == "ZZ":
                return True
                
            return False
            
    except Exception:
        return True






## Punto F

def coordinateuncertaintyinmeters_validation(record):
    """Validates the "coordinateUncertaintyInMeters" value in a record.
    The value is considered valid if it is a non-negative number and does not exceed 100 meters.
    Args:
        record (dict): A dictionary representing a single record from the dataset.
    Returns:
        bool: True if the "coordinateUncertaintyInMeters" value is valid, False otherwise
    """

    try:
        rawcoor = record["coordinateUncertaintyInMeters"]
    except (KeyError, TypeError):
        return False

    try:
        coor = float(rawcoor)
        if 0 <= coor <= 100:
            return True
        else:
            return False
    except (ValueError, TypeError):
        return False





## Punto G




def records_with_invalid_dates(filePath, delim, encod):

    """
    Identifies records in a dataset that contain invalid dates in the "eventDate" field.

    Args:           
        filePath (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        encod (str): Encoding of the file.

    Returns:
        list: A list of records with invalid dates.
    """

    invalid_dates = []
    with open(filePath, encoding=encod) as file:
        reader = csv.DictReader(file, delimiter=delim)
        for record in reader:
            date = record["eventDate"]
            if not is_valid_date(date):
                invalid_dates.append(record)
    return invalid_dates


def taxonimic_information_validation(filePath, delim, encod):

    """
    Validates the taxonomic information in a dataset by checking if the "kingdom", "phylum", "class", "family", and "scientificName" fields are not empty.

    Args:           
        filePath (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        encod (str): Encoding of the file.
    Returns:        
        list: A list of records with invalid taxonomic information.
    """
    taxonimic_invalid_records = []
    with open(filePath, encoding=encod) as file:
        reader = csv.DictReader(file, delimiter=delim)
        for record in reader:
            if (record["kingdom"] == "") or (record["family"] == "") or (record["scientificName"] == ""):
                taxonimic_invalid_records.append(record)
    return taxonimic_invalid_records


def dataset_quality_summary(filePath, delim, encod):

    """
    Generates a summary of the dataset quality by counting total records, invalid coordinates, invalid dates, duplicated IDs, and records with invalid taxonomic information.

    Args:        
        filePath (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        encod (str): Encoding of the file.

    Returns:
        tuple: A tuple containing the summary dictionary and the quality report string.
    """



    invalid_coordinates, coordinates_aux = latitude_longitude_range90(filePath, delim, encod)
    duplicated_ids = id_duplicate(filePath, delim, encod)


    summary = {
        "total_records": reading.ret_record_count(filePath, delim, encod),
        "invalid_coordinates_records": invalid_coordinates,
        "invalid_dates_records": records_with_invalid_dates(filePath, delim, encod),
        "duplicated_ids": duplicated_ids,
        "records_with_invalid_taxonimic_information": taxonimic_information_validation(filePath, delim, encod),
    }
    
    report = (f"El dataset contiene un total de {(summary['total_records'])} registros, de los cuales {len(summary['invalid_coordinates_records'])} tienen coordenadas inválidas, {len(summary['invalid_dates_records'])} tienen fechas inválidas y hay {len(summary['duplicated_ids'])} ID/s duplicado/s. \n")

    return summary, report





## Punto H

def south_america_validation(filePath, delim, encod):

    """
    Filters records in a dataset to include only those that fall within the geographic boundaries of South America.

    Args:
        filePath (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        encod (str): Encoding of the file.

    Returns:
        list: A list of records that are located within the geographic boundaries of South America.
    """
    #print(LatMin, LatMax, LonMin, LonMax)
    south_america_records = []
    with open(filePath, encoding=encod) as file:
        reader = csv.DictReader(file, delimiter=delim)
        for record in reader:
            try:
                lat = record["decimalLatitude"] 
            except KeyError:
                lat = record["latitudeDecimal"]
            try:                
                lon = record["decimalLongitude"]
            except KeyError:    
                lon = record["longitudeDecimal"]
            if (lat != "") and (lon != ""): 
                try:
                    latFloat = float(lat)
                    lonFloat = float(lon)
                    if ((LatMin < latFloat < LatMax) and (LonMin < lonFloat < LonMax)):
                        south_america_records.append(record)
                except ValueError:
                    print(f"Invalid latitude or longitude value: {lat}, {lon}")
    return south_america_records


## Punto I


def all_latitude_validations(filePath, delim, encod):
    """
    Identifies records with invalid latitude values in a dataset.
    Args:
        filePath (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        encod (str): Encoding of the file.

    Returns:
        list: A list of records with invalid latitude values.
    """


    invalid_coordinates, aux = latitude_longitude_range90(filePath, delim, encod)

    latitude_invalid_records = []

    for record in invalid_coordinates:
        try:
            lat = record["decimalLatitude"] 
        except KeyError:
            lat = record["latitudeDecimal"]

        if (lat == ""):
            record["decimalLatitude"] = None
        else: 
            try:
                latFloat = float(lat)
                if not (-90.0 < latFloat < 90.0):
                    latitude_invalid_records.append(record)
            except ValueError:
                latitude_invalid_records.append(record)

    return latitude_invalid_records



def all_longitude_validations(filePath, delim, encod):

    """ Identifies records with invalid longitude values in a dataset.
    
    Args:
        filePath (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        encod (str): Encoding of the file.

    Returns:
        list: A list of records with invalid longitude values.
    """

    invalid_coordinates, _ = latitude_longitude_range90(filePath, delim, encod)

    longitude_invalid_records = []

    for record in invalid_coordinates:
        try:                
            lon = record["decimalLongitude"]
        except KeyError:    
            lon = record["longitudeDecimal"]
        if (lon == ""):
            longitude_invalid_records.append(record)
        else:
            try:
                lonFloat = float(lon)
                if not (-180.0 < lonFloat < 180.0):
                    longitude_invalid_records.append(record)
            except ValueError:
                longitude_invalid_records.append(record)    

    return longitude_invalid_records




def coords_validation(row, col_decimal_latitude,col_decimal_longitude):
    """
    Validates the geographic coordinates (latitude and longitude) of a dataset row.

    Args:
        row (pd.Series): A single row from a pandas DataFrame.
        col_decimal_latitude (str): The column name containing the decimal latitude.
        col_decimal_longitude (str): The column name containing the decimal longitude.

    Returns:
        bool: True if both coordinates are valid, non-null numbers within their respective 
        geographic ranges (-90.0 to 90.0 for latitude, -180.0 to 180.0 for longitude). 
        False otherwise.
    """
    lat, lon = row[col_decimal_latitude], row[col_decimal_longitude]
    if pd.isna(lat) or pd.isna(lon) or str(lat).strip() == "" or str(lon).strip() == "": 
        return False 
    try:
        lat_float = float(str(lat).replace(",", "."))
        lon_float = float(str(lon).replace(",", "."))
        return (-90.0 <= lat_float <= 90.0) and (-180.0 <= lon_float <= 180.0)
    except ValueError:
        return False

def coordinateuncertaintyinmeters_validation_pandas(x):
    """
    Validates the coordinate uncertainty value to ensure it is not missing or blank.

    Args:
        x (str, float, or int): The value of the coordinate uncertainty from the dataset.

    Returns:
        bool: True if the value is present and not an empty string. False if the value 
        is null (NaN) or consists only of empty space.
    """
    if pd.isna(x) or str(x).strip() == "": 
        return False
    else:
        return True