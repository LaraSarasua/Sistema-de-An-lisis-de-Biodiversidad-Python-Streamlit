import csv
from pathlib import Path
from utils import generate_output_name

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

    new_name = generate_output_name(input_path)
    
    output_path = Path("processed_datasets")

    deleted = 0

    with open(input_path, encoding = encoding) as infile, \
         open(output_path / new_name, "w", encoding = encoding, newline="") as outfile:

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
        
    if deleted == 0:
         print(" No se han eliminado registros debido al ID inexistente: ", id_value)
    else:
         print("Se elimino el registro con exito.")
    
    return deleted

#FUNCION 6b

def delete_records_by_values(input_path, id_column, values, delimiter, encoding):
     """
          Hacer docstring
     """

     input_path = Path(input_path)

     new_name = generate_output_name(input_path)

     output_dir = Path("processed_datasets")

     deleted = 0


     with open(input_path, encoding=encoding) as infile, \
          open(output_dir / new_name, "w", encoding=encoding, newline="") as outfile:

          reader = csv.DictReader(infile, delimiter=delimiter)

          if reader.fieldnames is None or id_column not in reader.fieldnames:
               print("La columna ingresada no existe.")
               return 0

          writer = csv.DictWriter(outfile, fieldnames = reader.fieldnames, delimiter=delimiter)
          writer.writeheader()

          values_set = set(values)

          for record in reader:
               if record[id_column] in values_set:
                    deleted += 1
               else:
                    writer.writerow(record)
          
     if deleted == 0:
          print("No se eliminaron registros.")
     else:
          print("Se eliminaron los registros con los valores ingresados.")
     return deleted

#FUNCION 6C

def delete_records_by_condition(input_path, id_column, condition, value, delimiter, encoding):
     """
          docstring...
     """

     input_path = Path(input_path)
     
     output_path = Path("processed_datasets")

     new_name = generate_output_name(input_path)

     deleted = 0

     with open(input_path, encoding = encoding) as infile, \
          open(output_path, "w", encoding = encoding, newline="") as outfile:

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
     
     return deleted






         


