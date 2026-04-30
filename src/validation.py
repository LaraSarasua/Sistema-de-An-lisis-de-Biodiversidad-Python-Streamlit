import csv
from pathlib import Path
from datetime import datetime

from numpy import record


LatMax = 56.0

LatMin = 12.0

LonMax = 81.0

LonMin = 35.0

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
            lat = record["decimalLatitude"]
            lon = record["decimalLongitude"]
            if (lat == "") or (lon == ""):
                invalid.append(record)
            else: 
                try:
                    latFloat = float(lat)
                    lonFloat = float(lon)
                    if not ((-90.0 < latFloat < 90.0) and (-180.0 < lonFloat < 180.0)):
                        invalid.append(record)
                except ValueError:
                    invalid.append(record)
    return invalid, len(invalid)





## Punto B

def search_pos (filePath, delim, encod):
    with open (filePath, encoding = encod) as file:
        reader = csv.reader(file, delimiter = delim)
        header = next(reader)
        latPos = -1
        lonPos = -1
        for i,key in enumerate(header):
            if key == "decimalLatitude" or key == "latitudeDecimal":
                latPos = i
            if key == "decimalLongitude" or key == "longitudeDecimal":
                lonPos = i
            if (latPos != -1) and (lonPos != -1):
                break
    return latPos,lonPos


def exist_decimalLatitude_decimalLongitude (record , latPos, lonPos):
    exist = False
    lat = record[latPos]
    lon = record[lonPos]
    if (lat == "") and (lon != ""):
        exist = True
    if (lat != "") and (lon == ""):
        exist = True
    return exist





## Punto C

#def date_validation (date):

   #if datetime.strptime(date, "%d/%m/%y"):
    #    return True
   #else: 
  #       return False
def date_validation(date):
    try:
        datetime.strptime(date, "%d/%m/%y")
        return True
    except ValueError:
        return False




## Punto D

def id_duplicate (filePath, delim, encod):
    idList = []
    idListDuplicated = []
    with open (filePath, encoding= encod) as file:
        reader = csv.reader(file, delimiter=delim)
        next(reader)
        for record in reader:
            if (record[0] in idList):
                idListDuplicated.append(record[0])
            else:
                idList.append(record[0])
    return len(idListDuplicated), idListDuplicated





## Punto E

def countrycode_validation(countryCode):

    if (len(countryCode) != 2) or (not countryCode.isalpha()):
        return False
    else:
        return True





## Punto F

def coordinateuncertaintyinmeters_validation(record):

    rawcoor = record["coordinateUncertaintyInMeters"]
    
    try:
        coor = float(rawcoor)
        if coor < 0:
            return False
        elif coor > 100:
            return False
        else:
            return True
    except ValueError:
        return False





## Punto G

def records_amount(filePath, delim, encod):
    with open(filePath, encoding=encod) as file:
        reader = csv.reader(file, delimiter=delim)
        next(reader)
        count = sum(1 for record in reader)
    return count


def records_with_invalid_dates(filePath, delim, encod):
    invalid_dates = []
    with open(filePath, encoding=encod) as file:
        reader = csv.DictReader(file, delimiter=delim)
        for record in reader:
            date = record["eventDate"]
            if not date_validation(date):
                invalid_dates.append(record)
    return invalid_dates


def taxonimic_information_validation(filePath, delim, encod):
    taxonimic_invalid_records = []
    with open(filePath, encoding=encod) as file:
        reader = csv.DictReader(file, delimiter=delim)
        for record in reader:
            if (record["kingdom"] == "") or (record["phylum"] == "") or (record["class"] == "") or (record["family"] == "") or (record["scientificName"] == ""):
                taxonimic_invalid_records.append(record)
    return taxonimic_invalid_records


def dataset_quality_summary(filePath, delim, encod):

    invalid_coordinates, coordinates_aux = latitude_longitude_range90(filePath, delim, encod)
    duplicated_aux, duplicated_ids = id_duplicate(filePath, delim, encod)


    summary = {
        "total_records": records_amount(filePath, delim, encod),
        "invalid_coordinates_records": invalid_coordinates,
        "invalid_dates_records": records_with_invalid_dates(filePath, delim, encod),
        "duplicated_ids": duplicated_ids,
        "records_with_invalid_taxonimic_information": taxonimic_information_validation(filePath, delim, encod),
    }
    
    report = (f"El dataset contiene un total de {len(summary['total_records'])} registros, de los cuales {len(summary['invalid_coordinates_records'])} tienen coordenadas inválidas, {len(summary['invalid_dates_records'])} tienen fechas inválidas y {len(summary['duplicated_ids'])} tienen IDs duplicados. \n")

    return summary, report





## Punto H

def south_america_validation(filePath, delim, encod):

    south_america_records = []
    with open(filePath, encoding=encod) as file:
        reader = csv.DictReader(file, delimiter=delim)
        for record in reader:
            lat = record["decimalLatitude"]
            lon = record["decimalLongitude"]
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

    invalid_coordinates, aux = latitude_longitude_range90(filePath, delim, encod)

    latitude_invalid_records = []

    for record in invalid_coordinates:
        lat = record["decimalLatitude"]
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
    invalid_coordinates, _ = latitude_longitude_range90(filePath, delim, encod)

    longitude_invalid_records = []

    for record in invalid_coordinates:
        lon = record["decimalLongitude"]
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