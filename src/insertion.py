import csv
import validation
import register
import utils
from pathlib import Path

##lista de atributos
list_iadiza = [
    "license",
    "modified",
    "institutionCode",
    "collectionCode",
    "basisOfRecord",
    "occurrenceID",
    "catalogNumber",
    "recordedBy",
    "occurrenceStatus",
    "continent",
    "country",
    "countryCode",
    "stateProvince",
    "locality",
    "scientificName",
    "kingdom",
    "phylum",
    "class",
    "order",
    "family",
    "genus",
    "genericName",
    "specificEpithet",
    "taxonRank",
    "taxonomicStatus",
    "datasetKey",
    "lastInterpreted",
    "issue",
    "hascordinate",
    "hasgeospatiallssues",
    "taxonkey",
    "acceptedTaxonKey",
    "kingdomKey",
    "phylumKey",
    "classKey",
    "orderKey",
    "familyKey",
    "genusKey",
    "speciesKey",
    "species",
    "acceptedScientificName",
    "verbatimScientificName",
    "protocol",
    "lastParsed",
    "lastCrawled",
    "repatriated",
    "isSequenced",
    "gbifRegion",
    "publishedByGbifRegion",
    "iucnRedListCategory",
]

list_inaturalist = [
    "ocurrenceID",
    "basisOfRecord",
    "modified",
    "institutionCode",
    "collectionCode",
    "datasetName",
    "informationWithheld",
    "catalogNumber",
    "references",
    "recordedBy",
    "identifiedBy",
    "captive",
    "eventDate",
    "eventTime",
    "verbatimEventDate",
    "verbatimLocality",
    "decimalLatitude",
    "decimalLongitude",
    "coordinateUncertaintyInMeters",
    "geodeticDatum",
    "countryCode",
    "stateProvince",
    "identificationID",
    "dateIdentified",
    "taxonID",
    "scientificName",
    "taxonRank",
    "kingdom",
    "phylum",
    "class",
    "order",
    "family",
    "genus",
    "license",
    "rightsHolder",
    "publishingCountry",
    "sex",
    "lifeStage",
    "reproductiveCondition",
    "vitality",
    "dynamicProperties",
]

list_xeno = [
    "catalogNumber",
    "basisOfRecord",
    "collectionCode",
    "dynamicProperties",
    "genus",
    "specificEpithet",
    "scientificName",
    "taxonRank",
    "kingdom",
    "family",
    "higherClassification",
    "nomenclaturalCode",
    "vernacularName",
    "longitudeDecimal",
    "latitudeDecimal",
    "geodeticDatum",
    "country",
    "locality",
    "verbatimElevation",
    "recordedBy",
    "eventDate",
    "eventTime",
    "verbatimEventDate",
    "fieldNotes",
    "behavior",
    "sex",
    "lifestage",
    "preparations",
    "references",
    "Associated Taxa",
    "rightsHolder",
    "license",
]


required_fields = ["scientificName", "kingdom", "family", "genus"]
date_fields = [
    "eventDate",
    "eventTime",
    "verbatimEventDate",
    "dateIdentified",
    "modified",
]

##constantes
iadiza = "IADIZA"
inatura = "inaturalist"
xeno = "xeno"


## funcion correspondiente al ejercicio 4a,define una estructura
def define_structure(route, cod, delim):
    """
    Generates a base structure representing a dataset record,
    using the column names from the main file and excluding
    the identifier field (ID).

    The function opens the given CSV file, reads the header row,
    and returns a collection containing the attribute names that
    will be used to create a new record.

    Corresponds to exercise 4.A of the project.

    Args:
        route (str | Path): Path to the main dataset file.
        cod (str): File character encoding.
        delim (str): Field delimiter used in the file.

    Returns:
        set: Collection containing the column names, excluding
        the first column corresponding to the ID.
    """

    with open(route, "r", encoding=cod) as f:
        csv_reader = csv.reader(f, delimiter=delim)
        header = next(csv_reader)
        header = header[1:]

        record = {key for key in header}

        return record


## funcion correspondiente al ejercicio 4b
def generate_empty_record(columns):
    """
    Generates an empty record initialized from the given dataset columns.

    The function creates a dictionary where each column name is used
    as a key and every value is initialized as an empty string.
    This structure is useful for creating valid records before
    assigning user-provided data
    Corresponds to exercise 4.B of the project.

    Args:
        columns (iterable): Collection containing the column names
            of the dataset.

    Returns:
        dict: Dictionary with all columns as keys and empty strings
        as initial values.
    """

    return {column: "" for column in columns}


## funcion correspondiente al ejercicio 4c,valida un registro
def validate_record(record):
    """
    Validates a dataset record before insertion.

    The function applies different validation rules depending on the
    fields present in the record. It validates date fields, country
    codes, coordinate uncertainty values, and year format.

    If any validation fails, the function returns False.

    Args:
        record (dict): Dictionary representing the record to validate.

    Returns:
        bool: True if the record is valid, False otherwise.
    """

    for key, value in record.items():
        value = str(value).strip()

        if key in required_fields and value == "":
            return False

        if value == "":
            continue

        if key in date_fields:
            if not validation.date_validation(value):
                return False

        if key == "countryCode":
            if not validation.countrycode_validation(value):
                return False

        if key == "coordinateUncertaintyInMeters":
            if not validation.coordinateUncertaintyInMeters_validation(record):
                return False

        if key == "year":
            if not value.isdigit():
                return False

    return True


## funcion correspondiente al ejercicio 4d,prepara un registro


def get_max_id(reader):
    """
    Returns the highest numeric ID found in a dataset.

    The function reads all rows from the provided iterator, converts the
    first column value to an integer, and determines the maximum ID.

    Args:
        reader (iterator): CSV reader iterator containing dataset rows.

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
    Returns the highest numeric ID found in a Xeno-canto dataset.

    The function reads all rows from the provided iterator, extracts the
    numeric part of IDs formatted as number@XC, and determines the
    maximum value.

    Args:
        reader (iterator): CSV reader iterator containing dataset rows.

    Returns:
        int: Highest numeric ID found in the dataset.
    """

    max_id = 0

    for row in reader:
        number = int(row[0].split("@")[0])

        if number > max_id:
            max_id = number

    return max_id


def generate_new_id(path, delimiter, encoding="utf-8"):
    """
    Generates a new unique ID for a dataset based on its current records.

    The function reads the dataset file, detects the dataset type, and
    returns the next available identifier according to its ID format.

    For IADIZA and iNaturalist datasets, IDs are numeric and incremental.
    For Xeno-canto datasets, IDs use the format number@XC.

    Args:
        path (str): Path to the dataset file.
        delimiter (str): Field delimiter used in the dataset
            (e.g., ',' or '\\t').
        encoding (str): Character encoding of the file
            (e.g., 'utf-8').

    Returns:
        tuple: A tuple containing:
            - str: Generated new ID.
            - str: Name of the ID column.
    """

    path = Path(path)
    path_str = str(path).lower()

    with open(path, "r", encoding=encoding) as file:
        reader = csv.reader(file, delimiter=delimiter)
        header = next(reader)

        if iadiza.lower() in path_str or inatura.lower() in path_str:
            max_id = get_max_id(reader)
            return str(max_id + 1), header[0]

        elif xeno.lower() in path_str:
            max_id = get_max_xeno_id(reader)
            return f"{max_id + 1}@XC", header[0]

        raise ValueError(
            f"No se pudo determinar el tipo de dataset para la ruta: {path}"
        )


def prepare_record(new_id, id_field, record):
    """
    Creates a new record ready to be inserted into a dataset by adding
    the generated ID field to the provided record data.

    The function places the ID field first and then appends the rest of
    the record attributes.

    Args:
        new_id (str): Generated identifier for the new record.
        id_field (str): Name of the ID column in the dataset.
        record (dict): Dictionary containing the record data without the ID.

    Returns:
        dict: Dictionary representing the complete record including the ID.
    """

    new_record = {id_field: new_id}
    new_record.update(record)

    return new_record


def read_record_from_keyboard(record, list_fields):
    """
    Reads a new record from keyboard input using the provided dataset columns.

    The function creates a dictionary representing a new record. Only fields
    listed in important_fields are requested from the user. All remaining
    fields are initialized with empty strings.

    Args:
        columns (list): List of dataset column names.
        important_fields (list): List of fields that require user input.

    Returns:
        dict: Dictionary containing the new record with user-provided values
        and empty values for non-required fields.
    """
    for key in record:
        if key in list_fields:
            value = input(f"Ingrese {key}: ")
            record[key] = value
        else:
            record[key] = ""

    return record


# funcion para agregar uno o mas registros  4(f y g)
def insert_record(original_path, output_path, delimiter, encoding="utf-8"):
    """
    Inserts one or more new records into a dataset and generates a new file
    without modifying the original dataset.

    The function reads the original dataset, asks the user how many records
    will be inserted, reads each new record from keyboard input, validates it,
    generates the corresponding ID, and writes the resulting dataset to the
    given output path.

    Args:
        original_path (str): Path to the original dataset file.
        output_path (str): Path where the new dataset file will be generated.
        delimiter (str): Field delimiter used in the dataset (e.g., ',' or '\\t').
        encoding (str): Character encoding of the file (e.g., 'utf-8').

    Returns:
        None
    """
    log_path = original_path.parent
    original_path = Path(original_path)
    output_path = Path(output_path)

    try:
        records = []

        with open(original_path, "r", encoding=encoding, newline="") as file:
            reader = csv.reader(file, delimiter=delimiter)

            full_header = next(reader)
            header_without_id = define_structure(original_path, encoding, delimiter)

            for row in reader:
                record = {}

                for i, column in enumerate(full_header):
                    record[column] = row[i] if i < len(row) else ""

                records.append(record)

        amount = int(input("cantidad de registros a ingresar: "))

        last_id, id_field = generate_new_id(original_path, delimiter, encoding)

        if "@" in last_id:
            current_id = int(last_id.split("@")[0])
            xeno_format = True
        else:
            current_id = int(last_id)
            xeno_format = False

        valid_operation = True

        for i in range(amount):

            empty_record = generate_empty_record(header_without_id)

            if iadiza in str(original_path):
                new_record = read_record_from_keyboard(empty_record, list_iadiza)

            if inatura in str(original_path):
                new_record = read_record_from_keyboard(empty_record, list_inaturalist)

            if xeno in str(original_path):
                new_record = read_record_from_keyboard(empty_record, list_xeno)

            if not validate_record(new_record):
                print("Invalid record")
                valid_operation = False
            else:
                if xeno_format:
                    new_id = f"{current_id}@XC"
                else:
                    new_id = str(current_id)

                record_with_id = prepare_record(new_id, id_field, new_record)
                records.append(record_with_id)

                current_id += 1

        if not valid_operation:
            print("No se generó el archivo porque hubo registros inválidos.")
            record = utils.return_operation(log_path, "INSERT", "ERROR")
            register.register_operation(record)
        else:
            if amount != 0:
                record = utils.return_operation(log_path, "INSERT", cant=amount)
                register.register_operation(record)
            with open(output_path, "w", encoding=encoding, newline="") as file:
                writer = csv.writer(file, delimiter=delimiter)

                writer.writerow(full_header)

                for record in records:
                    row = [record.get(column, "") for column in full_header]
                    writer.writerow(row)

    except Exception:
        record = utils.return_operation(log_path, "INSERT", "ERROR")
        register.register_operation(record)
