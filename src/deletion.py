import csv
import register
from pathlib import Path
from utils import generate_output_name
from validation import *

#FUNCION 6a

def delete_record_by_id(input_path, id_column, id_value, delimiter, encoding):
    """
    Deletes records from a dataset based on a given ID value and generates
    a new dataset in the 'processed_datasets' directory without modifying
    the original file.

    Args:
        input_path (str): Path to the original dataset file.
        id_column (str): Name of the column containing the record ID.
        id_value (str): ID value of the record to be removed.
        delimiter (str): Field delimiter used in the dataset (e.g., ',' or '\\t').
        encoding (str): Character encoding of the file (e.g., 'utf-8').

    Returns:
        int: Number of records deleted from the dataset.
    """
        
    input_path = Path(input_path)

    try:
        if not input_path.exists():
            raise FileNotFoundError("Input dataset not found.")

        new_name = generate_output_name(input_path)

        BASE_DIR = Path(__file__).resolve().parent.parent
        output_path = BASE_DIR / "processed_datasets"
        output_path.mkdir(parents=True, exist_ok=True)

        deleted = 0

        with open(input_path, encoding=encoding) as infile, \
             open(output_path / new_name, "w", encoding=encoding, newline="") as outfile:

            reader = csv.DictReader(infile, delimiter=delimiter)

            if reader.fieldnames is None or id_column not in reader.fieldnames: #Reviso que el id de la columna sea valido
                print("El nombre de columna ingresado no existe.")
                return 0

            writer = csv.DictWriter(outfile, fieldnames=reader.fieldnames, delimiter=delimiter)
            writer.writeheader()

            for record in reader:
                if record[id_column] == id_value: #si me coindice el valor a eliminar con el de la columna actual sumo los eliminados y no lo copio al nuevo dataset
                    deleted += 1
                else:
                    writer.writerow(record)

        ##modificacion de funciones 7e 
        record = {
            "fecha": register.return_date(),
            "dataset": input_path.parent.name,
            "operacion": "DELETE",
            "cantidad": deleted,
            "estado": ""
        }
        register.register_operation(record)

        if deleted == 0:
            print(" No se han eliminado registros debido al ID inexistente: ", id_value)
        else:
            print("Se elimino el registro con exito.")

        return deleted

    except Exception:
        
        record = {
            "fecha": register.return_date(),
            "dataset": input_path.parent.name,
            "operacion": "DELETE",
            "cantidad": 0,
            "estado": "ERROR"
        }

        register.register_operation(record)

#FUNCION 6b

def delete_records_by_values(input_path, id_column, values, delimiter, encoding):
    """
    Deletes records from a dataset where the value of a given column
    matches any value in a provided list, generating a new dataset
    in the 'processed_datasets' directory.

    Args:
        input_path (str): Path to the original dataset file.
        id_column (str): Name of the column used for filtering.
        values (list): List of values to be removed from the dataset.
        delimiter (str): Field delimiter used in the dataset.
        encoding (str): Character encoding of the file.

    Returns:
        int: Number of records deleted from the dataset.

    Raises:
        FileNotFoundError: If the input dataset does not exist.
        ValueError: If the specified column does not exist in the dataset.

    Notes:
        - The original dataset is NOT modified.
        - A new dataset is generated in 'processed_datasets'.
        - The filtering is optimized using a set for faster lookup.
        - Comparison is performed using exact match (string-based).
    """

    input_path = Path(input_path)

    try:
        if not input_path.exists():
            raise FileNotFoundError("Input dataset not found.")

        new_name = generate_output_name(input_path)

        BASE_DIR = Path(__file__).resolve().parent.parent
        output_path = BASE_DIR / "processed_datasets"
        output_path.mkdir(parents=True, exist_ok=True)

        deleted = 0

        with open(input_path, encoding=encoding) as infile, \
             open(output_path / new_name, "w", encoding=encoding, newline="") as outfile:

            reader = csv.DictReader(infile, delimiter=delimiter)

            if reader.fieldnames is None or id_column not in reader.fieldnames:
                print("La columna ingresada no existe.")
                return 0

            writer = csv.DictWriter(outfile, fieldnames=reader.fieldnames, delimiter=delimiter)
            writer.writeheader()

            values_set = set(values)

            for record in reader:
                if record[id_column] in values_set:
                    deleted += 1
                else:
                    writer.writerow(record)

        ##modificacion de funciones 7e 
        record = {
            "fecha": register.return_date(),
            "dataset": input_path.parent.name,
            "operacion": "DELETE",
            "cantidad": deleted,
            "estado": ""
        }
        register.register_operation(record)               

        if deleted == 0:
            print("No se eliminaron registros.")
        else:
            print("Se eliminaron los registros con los valores ingresados.")

        return deleted

    except Exception:
        record = {
            "fecha": register.return_date(),
            "dataset": input_path.parent.name,
            "operacion": "DELETE",
            "cantidad": 0,
            "estado": "ERROR"
        }
        register.register_operation(record)

#FUNCION 6C

def delete_records_by_condition(input_path, id_column, condition, value, delimiter, encoding):
    """
    Deletes records from a dataset based on a condition applied to a specific column,
    and generates a new dataset in the 'processed_datasets' directory.

    The function evaluates each record using a comparison operator and removes
    those that satisfy the condition.

    Supported operators:
         - '==': equal
         - '!=': not equal
         - '>': greater than
         - '<': less than
         - '>=': greater than or equal
         - '<=': less than or equal

    Args:
         input_path (str): Path to the original dataset file.
         id_column (str): Name of the column to evaluate.
         condition (str): Comparison operator to apply.
         value (str): Value to compare against.
         delimiter (str): Field delimiter used in the dataset.
         encoding (str): Character encoding of the file.

    Returns:
         int: Number of records deleted from the dataset.

    Raises:
         FileNotFoundError: If the input dataset does not exist.
         ValueError: If the specified column does not exist.
         ValueError: If the condition operator is not supported.

    Notes:
         - The original dataset is NOT modified.
         - A new dataset is generated in 'processed_datasets'.
         - The function attempts to cast values to float when possible
              to allow numeric comparisons.
         - If casting fails, comparison is performed as strings.
    """

    input_path = Path(input_path)

    try:
        if not input_path.exists():
            raise FileNotFoundError("Input dataset not found.")

        BASE_DIR = Path(__file__).resolve().parent.parent
        output_path = BASE_DIR / "processed_datasets"
        output_path.mkdir(parents=True, exist_ok=True)

        new_name = generate_output_name(input_path)

        deleted = 0

        with open(input_path, encoding=encoding) as infile, \
             open(output_path / new_name, "w", encoding=encoding, newline="") as outfile:

            reader = csv.DictReader(infile, delimiter=delimiter)

            if reader.fieldnames is None or id_column not in reader.fieldnames: 
                print("No existe el id de la columna ingresada.")
                return 0
            
            writer = csv.DictWriter(outfile, fieldnames=reader.fieldnames, delimiter=delimiter)
            writer.writeheader()

            for record in reader:
                cell_value = record[id_column]

                #en el caso de que sea un numero lo que queremos comparar tratamos de convertir el string

                try:
                    cell_value = float(cell_value)
                    value_casted = float(value)
                except:
                    value_casted = value

                condition_met = False

                #preguntar si esta ok
                if condition == "==":
                    condition_met = cell_value == value_casted
                elif condition == "!=":
                    condition_met = cell_value != value_casted
                elif condition == ">":
                    condition_met = cell_value > value_casted
                elif condition == "<":
                    condition_met = cell_value < value_casted
                elif condition == ">=":
                    condition_met = cell_value >= value_casted
                elif condition == "<=":
                    condition_met = cell_value <= value_casted

                #si la condicion se cumple
                if condition_met:
                    deleted += 1
                else:
                    writer.writerow(record)

        print(f"Total de registros eliminados que cumplieron la condicion: {deleted} ")

        ##modificacion de funciones 7e 
        record = {
            "fecha": register.return_date(),
            "dataset": input_path.parent.name,
            "operacion": "DELETE",
            "cantidad": deleted,
            "estado": ""
        }
        register.register_operation(record)
        
        return deleted

    except Exception:
        record = {
            "fecha": register.return_date(),
            "dataset": input_path.parent.name,
            "operacion": "DELETE",
            "cantidad": 0,
            "estado": "ERROR"
        }

        register.register_operation(record)

#FUNCION 6E Y F

def sanitize_dataset(input_path, delimiter, encoding):
    """
    Cleans (sanitizes) a dataset by removing invalid records according to
    previously defined validation rules.

    The function reads the original dataset, applies multiple validation
    checks to each record, and writes only valid records into a new dataset
    located in the 'processed_datasets' directory.

    Validation rules applied:
    - Geographic coordinates must be numeric and within valid ranges.
    - eventDate must have a valid format and not be in the future.
    - countryCode must be valid (ISO-like format).
    - coordinateUncertaintyInMeters must be numeric, non-negative and <= 100.

    Args:
        input_path (str): Path to the original dataset file.
        delimiter (str): Field delimiter used in the dataset.
        encoding (str): File encoding.

    Returns:
        dict: A report containing:
            - total_records (int)
            - deleted_records (int)
            - percentage_deleted (float)
            - reasons (dict): count of each validation failure type

    Raises:
        FileNotFoundError: If the input file does not exist.
        IOError: If the file cannot be read or written.

    Notes:
        - The original dataset is NOT modified.
        - A new sanitized dataset is generated in 'processed_datasets'.
        - Multiple validation errors in a single record are all counted.
    """

    input_path = Path(input_path)
    try:
        if not input_path.exists():
            raise FileNotFoundError("Input dataset not found.")

        new_name = generate_output_name(input_path)
        BASE_DIR = Path(__file__).resolve().parent.parent
        output_path = BASE_DIR / "processed_datasets"
        output_path.mkdir(parents=True, exist_ok=True)

        total = 0
        deleted = 0

        # Contador de motivos de pq es invalido
        reasons = {
            "invalid_coordinates": 0,
            "invalid_date": 0,
            "invalid_country": 0,
            "invalid_uncertainty": 0
        }

        with open(input_path, encoding=encoding) as infile, \
             open(output_path / new_name, "w", encoding=encoding, newline="") as outfile:

            reader = csv.DictReader(infile, delimiter=delimiter)

            if reader.fieldnames is None:
                raise ValueError("Dataset has no header.")

            writer = csv.DictWriter(outfile, fieldnames=reader.fieldnames, delimiter=delimiter)
            writer.writeheader()

            for record in reader:
                total += 1
                invalid = False

                #validar coord
                lat = record.get("decimalLatitude", "")
                lon = record.get("decimalLongitude", "")

                try:
                    lat = float(lat)
                    lon = float(lon)

                    if not (-90 <= lat <= 90 and -180 <= lon <= 180):
                        reasons["invalid_coordinates"] += 1
                        invalid = True

                except:
                    reasons["invalid_coordinates"] += 1
                    invalid = True

                #validacion de fechas
                date_value = record.get("eventDate", "")
                if not date_validation(date_value):
                    reasons["invalid_date"] += 1
                    invalid = True

                #validacion de countrycode
                country = record.get("countryCode", "")
                if not countrycode_validation(country):
                    reasons["invalid_country"] += 1
                    invalid = True

                #validacion uncertainty
                if not coordinateuncertaintyinmeters_validation(record):
                    reasons["invalid_uncertainty"] += 1
                    invalid = True

                #Si es invalido sumo el contador de eliminados sino lo copio al nuevo datasets si esta ok
                if invalid:
                    deleted += 1
                else:
                    writer.writerow(record)

        percentage = (deleted / total * 100) if total > 0 else 0 #porcentaje de registros eliminados

        report = {
            "total_records": total,
            "deleted_records": deleted,
            "percentage_deleted": percentage,
            "reasons": reasons,
            "estado": ""
        }

        print("SANITIZATION REPORT")
        print(f"Total records: {total}")
        print(f"Deleted records: {deleted}")
        print(f"Percentage deleted: {percentage:.2f}%")
        print("Reasons:")
        for key, value in reasons.items():
            print(f" - {key}: {value}")

        ##modificacion de funciones 7e 
        record = {
            "fecha": register.return_date(),
            "dataset": input_path.parent.name,
            "operacion": "DELETE",
            "cantidad": deleted,
            "estado": ""
        }
        register.register_operation(record)    

        return report

    except Exception:
        record={   
            "fecha": register.return_date(),
            "dataset": input_path.parent.name,
            "operacion": "DELETE",
            "cantidad": 0,
            "estado": "ERROR"
        }
        register.register_operation(record)


