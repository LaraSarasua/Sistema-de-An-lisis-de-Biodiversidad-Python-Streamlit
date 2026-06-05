import csv
import os
import reading
import register
from pathlib import Path
from utils import return_operation
from reading import *
import pandas as pd
import numpy as np

import validation

# FUNCION 6a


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
    temp_path = input_path.with_suffix(".tmp")

    try:
        if not input_path.exists():
            raise FileNotFoundError("Input dataset not found.")

        deleted = 0

        with open(input_path, encoding=encoding) as infile, open(
            temp_path, "w", encoding=encoding, newline=""
        ) as outfile:

            reader = csv.DictReader(infile, delimiter=delimiter)

            if (
                reader.fieldnames is None or id_column not in reader.fieldnames
            ):  # Reviso que el id de la columna sea valido
                print("El nombre de columna ingresado no existe.")
                return 0

            writer = csv.DictWriter(
                outfile, fieldnames=reader.fieldnames, delimiter=delimiter
            )
            writer.writeheader()

            for record in reader:
                if (
                    record[id_column] == id_value
                ):  # si me coindice el valor a eliminar con el de la columna actual sumo los eliminados y no lo copio al nuevo dataset
                    deleted += 1
                else:
                    writer.writerow(record)

        ##modificacion de funciones 7e
        record = return_operation(input_path, "DELETE", cant=deleted)
        register.register_operation(record)

        if deleted == 0:
            print(" No se han eliminado registros debido al ID inexistente: ", id_value)
            os.remove(temp_path)
        else:
            os.replace(temp_path, input_path)
            print("Se elimino el registro con exito.")

        return deleted

    except Exception as e:
        if temp_path.exists():
            os.remove(temp_path)

        record = return_operation(input_path, "DELETE", "ERROR", 0)
        register.register_operation(record)

        raise e


# FUNCION 6b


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

        temp_path = input_path.with_suffix(".tmp")

        deleted = 0

        with open(input_path, encoding=encoding) as infile, open(
            temp_path, "w", encoding=encoding, newline=""
        ) as outfile:

            reader = csv.DictReader(infile, delimiter=delimiter)

            if reader.fieldnames is None or id_column not in reader.fieldnames:
                print("La columna ingresada no existe.")
                return 0

            writer = csv.DictWriter(
                outfile, fieldnames=reader.fieldnames, delimiter=delimiter
            )
            writer.writeheader()

            values_set = set(values)

            for record in reader:
                if record[id_column] in values_set:
                    deleted += 1
                else:
                    writer.writerow(record)

        ##modificacion de funciones 7e
        record = return_operation(input_path, "DELETE", cant=deleted)
        register.register_operation(record)

        if deleted == 0:
            print("No se eliminaron registros.")
            os.remove(temp_path)
        else:
            print("Se eliminaron los registros con los valores ingresados.")
            os.replace(temp_path, input_path)

        return deleted

    except Exception:
        if temp_path.exists():
            os.remove(temp_path)
        record = return_operation(input_path, "DELETE", "ERROR", 0)
        register.register_operation(record)


# FUNCION 6C


def delete_records_by_condition(
    input_path, id_column, condition, value, delimiter, encoding
):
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
        temp_path = input_path.with_suffix(".tmp")

        deleted = 0

        with open(input_path, encoding=encoding) as infile, open(
            temp_path, "w", encoding=encoding, newline=""
        ) as outfile:

            reader = csv.DictReader(infile, delimiter=delimiter)

            if reader.fieldnames is None or id_column not in reader.fieldnames:
                print("No existe el id de la columna ingresada.")
                return 0

            writer = csv.DictWriter(
                outfile, fieldnames=reader.fieldnames, delimiter=delimiter
            )
            writer.writeheader()

            for record in reader:
                cell_value = record[id_column]

                # en el caso de que sea un numero lo que queremos comparar tratamos de convertir el string

                try:
                    cell_value = float(cell_value)
                    value_casted = float(value)
                except:
                    value_casted = value

                condition_met = False

                # preguntar si esta ok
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

                # si la condicion se cumple
                if condition_met:
                    deleted += 1
                else:
                    writer.writerow(record)

        print(f"Total de registros eliminados que cumplieron la condicion: {deleted} ")

        ##modificacion de funciones 7e
        record = return_operation(input_path, "DELETE", cant=deleted)
        register.register_operation(record)

        if deleted > 0:
            os.replace(temp_path, input_path)
        else:
            os.remove(temp_path)

        return deleted

    except Exception:
        if temp_path.exists():
            os.remove(temp_path)

        record = return_operation(input_path, "DELETE", "ERROR", 0)
        register.register_operation(record)


# FUNCION 6E Y F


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

        temp_path = input_path.with_suffix(".tmp")

        total = 0
        deleted = 0

        # Contador de motivos de pq es invalido
        reasons = {
            "invalid_coordinates": 0,
            "invalid_date": 0,
            "invalid_country": 0,
            "invalid_uncertainty": 0,
        }

        with open(input_path, encoding=encoding) as infile, open(
            temp_path, "w", encoding=encoding, newline=""
        ) as outfile:

            reader = csv.DictReader(infile, delimiter=delimiter)

            if reader.fieldnames is None:
                raise ValueError("Dataset has no header.")

            writer = csv.DictWriter(
                outfile, fieldnames=reader.fieldnames, delimiter=delimiter
            )
            writer.writeheader()

            for record in reader:
                total += 1
                invalid = False

                # validar coord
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

                # validacion de fechas
                date_value = record.get("eventDate", "")
                if not validation.date_validation(date_value):
                    reasons["invalid_date"] += 1
                    invalid = True

                # validacion de countrycode
                country = record.get("countryCode", "")
                if not validation.countrycode_validation(country):
                    reasons["invalid_country"] += 1
                    invalid = True

                # validacion uncertainty
                if not validation.coordinateuncertaintyinmeters_validation(record):
                    reasons["invalid_uncertainty"] += 1
                    invalid = True

                # Si es invalido sumo el contador de eliminados sino lo copio al nuevo datasets si esta ok
                if invalid:
                    deleted += 1
                else:
                    writer.writerow(record)

        percentage = (
            (deleted / total * 100) if total > 0 else 0
        )  # porcentaje de registros eliminados

        report = {
            "total_records": total,
            "deleted_records": deleted,
            "percentage_deleted": percentage,
            "reasons": reasons,
            "estado": "",
        }

        print("SANITIZATION REPORT")
        print(f"Total records: {total}")
        print(f"Deleted records: {deleted}")
        print(f"Percentage deleted: {percentage:.2f}%")
        print("Reasons:")
        for key, value in reasons.items():
            print(f" - {key}: {value}")

        ##modificacion de funciones 7e
        record = return_operation(input_path, "DELETE", cant=deleted)
        register.register_operation(record)

        os.replace(temp_path, input_path)

        return report

    except Exception:
        if temp_path.exists():
            os.remove(temp_path)

        record = return_operation(input_path, "DELETE", "ERROR", 0)
        register.register_operation(record)


def sanitize_dataset_pandas(input_path, output_name, delim, enc, limit=None):
    """
    Sanitizes a biodiversity dataset by validating specific fields, removing completely
    empty columns, dropping duplicate records, and saving the cleaned data to a new CSV.

    Invalid fields (dates, country codes, coordinates, and uncertainties) are replaced
    with NaN.

    Args:
        input_path (str or Path): The file path to the input CSV dataset.
        output_name (str): The desired file name for the sanitized output CSV.
        delim (str): The delimiter used in the input CSV file.
        enc (str): The character encoding of the input CSV file.
        limit (int, optional): The maximum number of rows to read. Defaults to None (read all).

    Returns:
        dict or None: A dictionary containing a summary report of the sanitization process
        (including initial and final record counts, duplicates removed, dropped columns,
        and invalid field counts). Returns None if an exception occurs during processing.
    """
    input_path = Path(input_path)

    try:
        if not input_path.exists():
            raise FileNotFoundError(f"Input dataset not found: {input_path}")

        BASE_DIR = Path(__file__).resolve().parent.parent
        output_path = BASE_DIR / "processed_datasets"
        output_path.mkdir(parents=True, exist_ok=True)

        df = pd.read_csv(
            input_path, delimiter=delim, encoding=enc, low_memory=False, nrows=limit
        )
        columns_list = df.columns.to_list()
        total_initial = len(df)

        reasons = {
            "invalid_coordinates_nulled": 0,
            "invalid_date_nulled": 0,
            "invalid_country_nulled": 0,
            "invalid_uncertainty_nulled": 0,
        }

        null_columns = reading.ret_fully_null_columns(df)
        df.drop(columns=null_columns, inplace=True)

        possible_date_cols = ["eventDate", "modified"]

        for date_col in possible_date_cols:
            if date_col in df.columns:

                mask_date = ~df[date_col].apply(validation.is_valid_date)

                # print(mask_date)

                reasons["invalid_date_nulled"] += mask_date.sum()
                df.loc[mask_date, date_col] = np.nan

        # Codigo de pais
        if "countryCode" in df.columns:

            mask_country = df["countryCode"].apply(validation.countrycode_validation)
            reasons["invalid_country_nulled"] = mask_country.sum()
            df.loc[mask_country, "countryCode"] = np.nan

        # Coordenadas
        col_decimal_latitude = (
            "decimalLatitude"
            if "decimalLatitude" in columns_list
            else "latitudeDecimal"
        )
        col_decimal_longitude = (
            "decimalLongitude"
            if "decimalLongitude" in columns_list
            else "longitudeDecimal"
        )

        if col_decimal_longitude in df.columns and col_decimal_latitude in df.columns:

            mask_coords = ~df.apply(
                lambda row: validation.coords_validation(
                    row,
                    col_decimal_latitude=col_decimal_latitude,
                    col_decimal_longitude=col_decimal_longitude,
                ),
                axis=1,
            )

            reasons["invalid_coordinates_nulled"] = mask_coords.sum()

            df.loc[mask_coords, [col_decimal_latitude, col_decimal_longitude]] = np.nan

        # Incertidumbre
        if "coordinateUncertaintyInMeters" in df.columns:
            mask_uncert = ~df["coordinateUncertaintyInMeters"].apply(
                validation.coordinateuncertaintyinmeters_validation_pandas
            )
            reasons["invalid_uncertainty_nulled"] = mask_uncert.sum()
            df.loc[mask_uncert, "coordinateUncertaintyInMeters"] = np.nan

        # Duplicados
        df.drop_duplicates(inplace=True)
        total_final = len(df)
        deleted_duplicates = total_initial - total_final

        # Salida
        output_file = output_path / output_name
        df.to_csv(output_file, index=False, encoding="utf-8")

        # Estadisticas
        report = {
            "total_records_initial": total_initial,
            "total_records_final": total_final,
            "deleted_duplicates": deleted_duplicates,
            "empty_columns_dropped": null_columns,
            "fields_nulled_reasons": reasons,
            "estado": "SUCCESS",
        }

        print(f"\n--- Ruta original: {input_path.name} ---")
        print(f"Total inicial: {total_initial} | Total final: {total_final}")
        print(f"Duplicados eliminados: {deleted_duplicates}")
        print(f"Columnas vacías eliminadas: {len(null_columns)}")
        print("Campos invalidados (reemplazados por nulos):")
        for key, value in reasons.items():
            print(f" - {key}: {value}")

        return report

    except Exception as e:
        print(f"Error procesando {input_path}: {e}")
        return None
