import csv
import validation
from pathlib import Path



def definestructure(route,cod,delim):
    
    """
Generates a base structure representing a dataset record,
using the column names from the main file and excluding
the identifier field (ID).

The function opens the given CSV file, reads the header row,
and returns a collection containing the attribute names that
will be used to create a new record.

Corresponds to exercise 4.A of the project.

Parameters:
    route (str | Path): Path to the main dataset file.
    cod (str): File character encoding.
    delim (str): Field delimiter used in the file.

Returns:
    set: Collection containing the column names, excluding
    the first column corresponding to the ID.
"""
    
    with open(route,"r",encoding=cod,) as f:
       csv_reader=csv.reader (f,delimiter=delim)
       header=next(csv_reader)    
       header=header[1:]
       record = {key for key in header }
       return record                
     

def generateemptyrecord(colums):
    """
Generates an empty record initialized from the given dataset columns.

The function creates a dictionary where each column name is used
as a key and every value is initialized as an empty string.
This structure is useful for creating valid records before
assigning user-provided data.

Corresponds to exercise 4.B of the project.

Parameters:
    columnas (iterable): Collection containing the column names
    of the dataset.

Returns:
    dict: Dictionary with all columns as keys and empty strings
    as initial values.
"""
    
    return {record:"" for record in colums}




def validaterecord(record):
    
    """
Validates a record before inserting it into the dataset.

The function reuses validation utilities developed in exercise 3
to verify data quality and consistency. It checks geographic
completeness, date validity, country codes, coordinate uncertainty,
and ensures that the year field contains numeric data when present.

Corresponds to exercise 4.C of the project.

Parameters:
    record (dict): Record to validate. Keys represent column names
    and values represent the data to be inserted.

Returns:
    bool: True if the record passes all validations,
    False otherwise.
"""
    

    if not ejercicio3.func3b(record):
        return False 
    
    if not ejercicio3.func3c(record):
        return False

    if "countryCode" in record:
        if not ejercicio3.func3e(record["countryCode"]):
            return False
    
    if "coordinateUncertaintyInMeters" in record:
        if not ejercicio3.func3f(record["coordinateUncertaintyInMeters"]):
            return False
    
    if "year" in record:
         valor = record["year"].strip()

         if valor != "":
            if not valor.isdigit():
              return False

    return True


## funcion correspondiente al ejercicio 4d



def get_max_id(reader):
    """
Finds the highest numeric identifier present in the dataset.

The function reads all rows from the given CSV reader,
interprets the first column as an integer ID, and returns
the maximum value found.

Parameters:
    reader (csv.reader): CSV reader positioned after the header row.

Returns:
    int: Highest numeric ID found in the dataset.
"""

    max_id = 0

    for row in reader:
        current_id = int(row[0])

        if current_id > max_id:
            max_id = current_id

    return max_id


def get_max_xeno_id(reader):
    
    """
Finds the highest identifier used in Xeno-style records.

The function reads all rows from the given CSV reader,
extracts the numeric portion of identifiers formatted as
number@suffix (for example: 125@XC), and returns the
highest numeric value found.

Parameters:
    reader (csv.reader): CSV reader positioned after the header row.

Returns:
    int: Highest numeric portion of the Xeno-style IDs.
"""

    max_id = 0

    for row in reader:
        number = int(row[0].split("@")[0])

        if number > max_id:
            max_id = number

    return max_id


def generate_new_id(path, delimiter, encoding="utf-8"):

    """
Generates a new valid identifier according to the dataset type.

The function reads the dataset file, detects the identifier
format based on the dataset source, and creates the next
available ID. Numeric datasets receive an auto-incremented
numeric ID, while Xeno-style datasets receive an ID in the
format number@XC.

Parameters:
    path (str | Path): Path to the dataset file.
    delimiter (str): Field separator used in the file.
    encoding (str): Character encoding of the file.

Returns:
    tuple: Contains the new generated ID and the name of
    the identifier column.
"""

    path = Path(path)

    with open(path, "r", encoding=encoding) as file:
        reader = csv.reader(file, delimiter=delimiter)
        header = next(reader)

        if "IADIZA" in str(path) or "natura" in str(path):
            max_id = get_max_id(reader)
            return str(max_id + 1), header[0]

        if "xeno" in str(path):
            max_id = get_max_xeno_id(reader)
            return f"{max_id + 1}@XC", header[0]


def prepare_record(record, path, delimiter, encoding="utf-8"):


    """
Builds a new record ready to be inserted into the dataset.

The function generates a new identifier according to the
dataset type, places the ID field first, and then adds the
remaining values from the provided record.

Corresponds to exercise 4.D of the project.

Parameters:
    record (dict): Record data without the identifier field.
    path (str | Path): Path to the dataset file.
    delimiter (str): Field separator used in the file.
    encoding (str): Character encoding of the file.

Returns:
    dict: New record including the generated ID and all
    provided fields, ready for insertion.
"""

    new_id, id_field = generate_new_id(path, delimiter, encoding)

    new_record = {id_field: new_id}
    new_record.update(record)

    return new_record


    
def read_record_from_keyboard(columns):
    """
Reads field values from keyboard input and builds a new record.

The function requests one value for each provided column name
and stores the entered data in a dictionary using the field
names as keys.

Used to create records interactively before insertion into
the dataset.

Parameters:
    columns (iterable): Collection of field names that must
    be completed by the user.

Returns:
    dict: Record containing the values entered by the user.
"""

 

    important_fields = [
        "scientificName",
        "countryCode",
        "decimalLatitude",
        "decimalLongitude",
        "eventDate",
        "year",
        "basisOfRecord",
        "recordedBy"
    ]

    record = {}

    for field in columns:

        if field in important_fields:
            value = input(f"Enter {field}: ").strip()
        else:
            value = ""

        record[field] = value

    return record


def insert_record(original_path, output_path, delimiter, encoding="utf-8"):
    """
Inserts a new record into a dataset and creates an updated output file.

The function reads all records from the original dataset,
requests a new record from keyboard input, generates the
corresponding identifier, appends the new record to the end
of the dataset, and writes the complete result into a new file.

Corresponds to exercise 4.F of the project.

Parameters:
    original_path (str | Path): Path to the original dataset file.
    output_path (str | Path): Path where the updated dataset
    will be saved.
    delimiter (str): Field separator used in the file.
    encoding (str): Character encoding of the file.

Returns:
    None
"""
    original_path = Path(original_path)
    output_path = Path(output_path)

    records = []

    with open(original_path, "r", encoding=encoding, newline="") as file:
        reader = csv.reader(file, delimiter=delimiter)

        full_header = next(reader)
        header_without_id = definestructure(original_path, encoding, delimiter)

        for row in reader:
            record = {}

            for i, column in enumerate(full_header):
                record[column] = row[i] if i < len(row) else ""

            records.append(record)

    new_record = read_record_from_keyboard(header_without_id)
   
   # if not validaterecord(new_record):
    #    print("Invalid record. It was not inserted.")##esta comentado porque faltan funciones
     #   return None

    new_record = prepare_record(new_record, original_path, delimiter, encoding)

    records.append(new_record)

    with open(output_path, "w", encoding=encoding, newline="") as file:
        writer = csv.writer(file, delimiter=delimiter)

        writer.writerow(full_header)

        for record in records:
            row = [record[column] for column in full_header]
            writer.writerow(row)





    
