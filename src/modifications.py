import csv
import validation
import register
import utils
import os


def search_records(df, filters):
    """
    Searches for records in the DataFrame that match multiple criteria simultaneously.

    Args:
        df (pd.DataFrame): The original DataFrame to search in.
        filters (dict): A dictionary where keys are column names and values are 
                        the desired search terms. e.g., {"countryCode": "AR"}.

    Returns:
        list: A list of dictionaries, where each dictionary represents a
                complete original record that matches all the search criteria.
    """

    #Para no modificar el original
    df_filtered = df.copy()
    
    for key, value in filters.items():
        if key in df_filtered.columns:
            df_filtered = df_filtered[df_filtered[key].astype(str).str.contains(str(value), case=False, na=False)]
            
    #Para no romper el modulo,que me devuelva lista de diccionarios
    df_filtered = df_filtered.fillna("")
    records_list = df_filtered.to_dict(orient="records")
        
    return records_list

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



def _core_update(route, delim, enc, id_record, updates_dict):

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

    temp_route = route.with_name(route.name + ".tmp")
    try:
        try:
            _validate_updates(updates_dict)
        except ValueError as ve:
            record = utils.return_operation(route, "UPDATE", "ERROR")
            register.register_operation(record)
            return f"Error de validación: {ve}. El archivo no fue modificado."

        with open(route, "r", encoding=enc) as og_file, \
             open(temp_route, "w", encoding=enc, newline="") as output_file:

            reader = csv.DictReader(og_file, delimiter=delim)
            writer = csv.DictWriter(output_file, fieldnames=reader.fieldnames, delimiter=delim)

            id_col = reader.fieldnames[0]
            writer.writeheader()

            update_count = 0
            for record in reader:
                if record[id_col] == str(id_record):
                    record.update(updates_dict)
                    update_count += 1
                writer.writerow(record)

        if update_count > 0: 
            # Una vez que me aseguré de que los cambios SI se hicieron, reemplazo el archivo
            if temp_route.exists():
                os.replace(temp_route, route)

            record = utils.return_operation(route, "UPDATE", cant = update_count)
            register.register_operation(record)
            return f"Registro con ID {id_record} actualizado correctamente."

        else: # Si hubo algún error para encontrar el ID. 
            if temp_route.exists(): os.remove(temp_route) # Borro el archivo temporal
            record = utils.return_operation(route, "UPDATE", "ERROR")
            register.register_operation(record)
            return f"Error. No se encontró el ID {id_record}. No se modificó el archivo."

    except FileNotFoundError:
        if temp_route.exists(): os.remove(temp_route) 
        record = utils.return_operation(route, "UPDATE", "ERROR")
        register.register_operation(record)

        return "Error: No se encontró el archivo en la ruta especificada."

    except Exception as e:
        # Si ocurre un error inesperado a mitad del proceso, elimino el archivo a medio hacer
        if temp_route.exists(): os.remove(temp_route)
        record = utils.return_operation(route, "UPDATE", "ERROR")
        register.register_operation(record)
        return f"Error inesperado: {e}. No se modificó el archivo."


def update_record (route, delim, enc, id_record, column_name, new_value):
    changes = {column_name:new_value}
    return _core_update(route, delim, enc, id_record, changes)


def update_multiple_records (route, delim, enc, id_record, new_values):
    
    return _core_update(route, delim, enc, id_record, new_values)
