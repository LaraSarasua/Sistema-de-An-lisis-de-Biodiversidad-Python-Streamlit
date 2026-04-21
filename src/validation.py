import csv
from pathlib import Path

file_route = Path("..") / "raw_datasets" / "inaturalist-filtered" / "observations.csv"
delimiter = ","
encoding ="UTF-8" 



def latitude_longitude_range90(filePath, encod, delim):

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
     




