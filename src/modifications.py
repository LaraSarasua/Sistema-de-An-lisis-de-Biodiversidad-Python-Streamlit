import csv
import validation
from pathlib import Path

#Completar 5D (agregar las validaciones)

def search_records(route, delim, enc, filters):
    """
        Searches for records in the dataset that match multiple criteria simultaneously.


        Args:
            route (str | Path): Path to the dataset file.
            delim (str): Field delimiter used in the dataset.
            enc (str): Character encoding of the file.
            filters (dict): A dictionary where keys are column names and values are
                        the desired search terms (e.g., {"countryCode": "AR"}).


        Returns:
            list[dict]: A list of dictionaries, where each dictionary represents a
                        complete record that matches the search criteria.
    """
    with open(route, encoding = enc) as file:

        reader = csv.DictReader(file, delimiter=delim)
        records_filtered = []

        for record in reader:
            ok = True
            for key, value in filters.items():
                if str(record[key].lower()) != str(value.lower()): #Fuerzo a str y minúsculas para evitar errores de tipeo
                    ok = False
                    break
            if ok:
                records_filtered.append(record)

    return records_filtered




def _core_update(og_route, output_route, delim, enc, id_record, updates_dict):
    """
    Internal helper function to update one or more fields in a specific record.

    Args:
        og_route (str | Path): Path to the source dataset.
        output_route (str | Path): Path where the processed dataset will be saved.
        delim (str): Field delimiter (e.g., '\t').
        enc (str): Character encoding (e.g., 'utf-8').
        id_record (str | int): The unique identifier to search for in the first column.
        updates_dict (dict): A dictionary mapping column names to their new values.

    Returns:
        None: The output is written directly to the file system.
    """
    with open(og_route, "r", encoding=enc) as og_file, \
         open(output_route, "w", encoding=enc, newline="") as output_file:
        
        reader = csv.DictReader(og_file, delimiter=delim)
        writer = csv.DictWriter(output_file, fieldnames=reader.fieldnames, delimiter=delim)
        
        id_col = reader.fieldnames[0]
        writer.writeheader()
        
        for record in reader:
            if record[id_col] == str(id_record):
                record.update(updates_dict) 
            writer.writerow(record)


def update_record (og_route, output_route, delim, enc, id_record, column_name, new_value):
    """
    Calls the _core_updates function to update a specific field in a record identified by its ID and saves 
    the result into a new file.

    Args:
        og_route (str | Path): Path to the original dataset (source).
        output_route (str | Path): Path where the updated dataset will be saved.
        delim (str): Field delimiter (e.g., '\t' or ',').
        enc (str): Character encoding (e.g., 'utf-8').
        id_record (str | int): The unique identifier of the record to update.
        column_name (str): The name of the column/field to be modified.
        new_value (str): The new value to assign to the specified field.

    Returns:
        None: The results are written directly to the output_route file from the core_update function.
    """
    changes = {column_name:new_value}
    _core_update(og_route, output_route, delim, enc, id_record, changes)


def update_multiple_records (og_route, output_route, delim, enc, id_record, new_values):
    """
        Calls the _core_updates function to update multiple fields in a record identified by its ID and saves 
        the result into a new file.

        Args:
            og_route (str | Path): Path to the original dataset (source).
            output_route (str | Path): Path where the updated dataset will be saved.
            delim (str): Field delimiter (e.g., '\t' or ',').
            enc (str): Character encoding (e.g., 'utf-8').
            id_record (str | int): The unique identifier of the record to update.
            new_values (dict): A dictionary mapping column names to their new values. (e.g.,'{"country": "Argentina",
                                                                                            "stateProvince": "Buenos Aires"})
        Returns:
            None: The results are written directly to the output_route file from the core_update function.
        """
    _core_update(og_route, output_route, delim, enc, id_record, new_values)
