import csv
import validation
import register
from pathlib import Path


def search_records(route, delim, enc, filters):
    """
        Searches for records in the dataset that match multiple criteria simultaneously.

        Args:
            route (str): Path to the dataset file.
            delim (str): Field delimiter used in the CSV dataset (e.g., ',').
            enc (str): Character encoding of the file (e.g., 'utf-8').
            filters (dict): A dictionary where keys are column names and values are
                            the desired search terms (e.g., {"countryCode": "AR"}).

        Returns:
            list: A list of dictionaries, where each dictionary represents a
                complete original record that matches all the search criteria.
    """
    records_filtered = []
    filters_normalized = {str(k).lower(): str(v).lower() for k, v in filters.items()} # Creo un dict nuevo para normalizar todo a strings en minúscula.
    try:
        with open(route, encoding=enc) as file:
            reader = csv.DictReader(file, delimiter=delim)

            for record in reader:
                record_normalized = {k.lower(): v.lower() for k, v in record.items()} # Para comparar, también normalizo el registro que estoy leyendo.

                ok = True
                for key, value in filters_normalized.items():
                    #if record_normalized[key] != value:
                    if value not in record_normalized.get(key,""):
                        ok = False
                        break

                if ok:
                    records_filtered.append(record)

    except Exception as e:
        print(f"Error al buscar: {e}")
        record = {
            "fecha": register.return_date(),
            "dataset": route.parent.name,
            "operacion": "UPDATE",
            "cantidad": 0,
            "estado": "ERROR"
        }

        register.register_operation(record)

    return records_filtered

def _validate_updates(updates_dict):
    """
    Internal function that evaluates the new values intended for update using specific validation rules from validation.py.

    Args:
        updates_dict (dict): A dictionary where keys are the column names to be
                             updated and values are the new data to be validated.

    Raises:
        ValueError: If any value fails to meet the formatting or range rules 
                    defined for its specific column.
    """
    for column, value in updates_dict.items():
        
        if column == "eventDate":
            if not validation.date_validation(value):
                raise ValueError(f"Formato de fecha inválido para '{value}'.")

        elif column == "countryCode":
            if not validation.countrycode_validation(value):
                raise ValueError(f"Código de país '{value}' inválido.")

        elif column == "coordinateUncertaintyInMeters":
            temp_record = {column:value}
            if not validation.coordinateuncertaintyinmeters_validation(temp_record):
                raise ValueError(f"'{value}' está fuera del rango de coordinadas.")



def _core_update(og_route, output_route, delim, enc, id_record, updates_dict):

    """
    Internal helper function to update one or more fields in a specific record and save the result.

    Args:
        og_route (str): Path to the original dataset (source file).
        output_route (str): Path where the new processed dataset will be saved.
        delim (str): Field delimiter used in the CSV files (e.g., ',').
        enc (str): Character encoding of the files (e.g., 'utf-8').
        id_record (str | int): The unique identifier to search for (assumed to be in the first column).
        updates_dict (dict): A dictionary mapping the column names to their new values.

    Returns:
        str: A descriptive message indicating the success of the operation, or detailing 
             any validation or reading errors that occurred during the process.
    """
    try:
        error_msg = None
        try:
            _validate_updates(updates_dict)
        except ValueError as ve:
            error_msg = str(ve)

        with open(og_route, "r", encoding=enc) as og_file, \
             open(output_route, "w", encoding=enc, newline="") as output_file:

            reader = csv.DictReader(og_file, delimiter=delim)
            writer = csv.DictWriter(output_file, fieldnames=reader.fieldnames, delimiter=delim)

            id_col = reader.fieldnames[0]
            writer.writeheader()

            found = False
            for record in reader:
                if error_msg is None and record[id_col] == str(id_record):
                    record.update(updates_dict)
                    found = True
                writer.writerow(record)

        if error_msg is not None:  #si se levantó una excepción
            record = {
                "fecha": register.return_date(),
                "dataset": og_route.parent.name,
                "operacion": "UPDATE",
                "cantidad": 0,
                "estado": "ERROR"
            }

            register.register_operation(record)
            return f"Error de validación: {error_msg} El archivo fue creado como copia exacta sin modificaciones."

        elif found: #Si el registro se actualizó
            record = {
                "fecha": register.return_date(),
                "dataset": og_route.parent.name,
                "operacion": "UPDATE",
                "cantidad": 1,
                "estado": ""
            }

            register.register_operation(record)
            return f"Registro con ID {id_record} actualizado correctamente."

        else: #Si hubo algún error para encontrar el registro (por usuario)
            record = {
                "fecha": register.return_date(),
                "dataset": og_route.parent.name,
                "operacion": "UPDATE",
                "cantidad": 0,
                "estado": "ERROR"
            }

            register.register_operation(record)
            return f"Error. No se encontró el ID {id_record}. El archivo fue creado como copia exacta sin modificaciones."

    except FileNotFoundError:
        record = {
            "fecha": register.return_date(),
            "dataset": og_route.parent.name,
            "operacion": "UPDATE",
            "cantidad": 0,
            "estado": "ERROR"
        }

        register.register_operation(record)

        return "Error: No se encontró el archivo de origen en la ruta especificada."

    except Exception as e:

        record = {
            "fecha": register.return_date(),
            "dataset": og_route.parent.name,
            "operacion": "UPDATE",
            "cantidad": 0,
            "estado": "ERROR"
        }

        register.register_operation(record)

        return f"Error inesperado: {e}"


def update_record (og_route, output_route, delim, enc, id_record, column_name, new_value):
    changes = {column_name:new_value}
    return _core_update(og_route, output_route, delim, enc, id_record, changes)


def update_multiple_records (og_route, output_route, delim, enc, id_record, new_values):
    
    return _core_update(og_route, output_route, delim, enc, id_record, new_values)

