import csv
import pandas as pd
import numpy as np

def open_and_print_file(route,delim,enc):

    """
    Opens a file and prints the first 10 records, excluding the header.

    Args:
        route (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        enc (str): Encoding of the file.

    Returns:
        None
    """

    with open(route, encoding=enc) as file:
    
        reader = csv.reader(file,delimiter=delim)
        next(reader)    #OMITO EL HEADER
        for i, record in enumerate(reader):    #ENUMERATE = CONTADOR + RECORRE
            if i >= 10:
                break
            print(record)


def ret_columns_list(route,delim,enc):
     
    """
    Retrieves the column names from a file.

    Args:
        route (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        enc (str): Encoding of the file.

    Returns:
        list[str]: List of column names found in the file.
    """
     
    with open(route,encoding=enc) as file:
        reader = csv.reader(file,delimiter=delim)
        header = next(reader)
        return header


def ret_index_and_columns(route,delim,enc):
        
    """
    Creates a mapping between column indices and their corresponding names.

    Args:
        route (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        enc (str): Encoding of the file.

    Returns:
        dict[int, str]: Dictionary where keys are column indices and values are column names.
    """

    dic = {}
    with open(route,encoding=enc) as file:
        reader = csv.reader(file,delimiter=delim)
        header = next(reader)
        for i,column in enumerate(header):
            dic[i] = column
    return dic
        

def ret_record_count(route, delim, enc):
    """
    Counts the number of records in a delimited file, excluding the header.

    Args:
        route (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        enc (str): Encoding of the file.

    Returns:
        int: Total number of records in the file.
    """
    
    with open(route,encoding=enc) as file:
        reader = csv.reader(file,delimiter=delim)
        next(reader)
        for i,record in enumerate(reader,start=1):
            pass
    return i
            

def ret_columns_with_none(route, delim, enc):
    """
    Identifies columns that contain missing or empty values in a delimited file, excluding "N/A".

    Args:
        route (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        enc (str): Encoding of the file.

    Returns:
        set[str]: Set of column names that have at least one missing or empty value.
    """

    columns_with_none = set()
    with open(route,encoding=enc) as file:
        reader = csv.reader(file,delimiter=delim)
        header = next(reader)
        for record in reader:
            for i,value in enumerate(record):
                #print(f'En columna {header[i]}({i}): VALOR {value}')
                if value.strip() == "" or value == "N/A":
                    columns_with_none.add(header[i])
            if len(header) == len(columns_with_none):    #SE SALE SI EN TODAS LAS COLUMNAS SE ENCONTRO VALOR NULO
                break
            
    return columns_with_none

# Modificada para que funcione en streamlit con pandas.
def ret_missing_data_perc(df):
    """
    Calculates the percentage of missing or empty values for each column in a DataFrame.
    It considers standard null values, empty strings (""), and literal "N/A" strings.

    Args:
        df (pandas.DataFrame): The DataFrame to be analyzed.

    Returns:
        dict[str, str]: Dictionary where keys are column names and values are the
        percentage of missing or empty values in each column.
    """
    result_dict = {}
    rec_count = len(df) 
    
    if rec_count == 0:  
        return result_dict
        
    for col in df.columns:
        missing_count = df[col].isna().sum() + (df[col] == "").sum() + (df[col] == "N/A").sum()
        
        perc = round((missing_count / rec_count) * 100, 2)
        
        result_dict[col] = f'{perc}%'
        
    return result_dict
            
def ret_distinct_values_count(route, delim, enc, column_name):
    """
    Counts the number of distinct values in a specified column of a delimited file, excluding "N/A".

    Args:
        route (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        enc (str): Encoding of the file.
        column_name (str): Name of the column to analyze.

    Returns:
        int: Number of distinct values present in the specified column.
        Returns None if the specified column does not exist in the file. In that case,
        an informative message is printed.
    """
    with open(route,encoding=enc) as file:
        reader = csv.DictReader(file,delimiter=delim)

        if column_name not in reader.fieldnames:
            print((f"La columna '{column_name}' no existe en el dataset."))
            return None
       
        values_list = []
        for record in reader:
            #print(record)
            if record[column_name] not in values_list and record[column_name] != "N/A" and record[column_name].strip() != "":
                values_list.append(record[column_name])

        #print(values_list)
    
    return len(values_list)


def ret_value_frequencies(route, delim, enc, column_name):
    """
    Calculates the frequency of occurrence of each value in a specified column
    of a delimited file, excluding "N/A".

    Args:
        route (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        enc (str): Encoding of the file.
        column_name (str): Name of the column to analyze.

    Returns:
        dict[str, int]: Dictionary where keys are the distinct values found in the
        specified column and values are their corresponding frequencies.

        Returns -1 if the specified column does not exist in the file.
    """
    with open(route,encoding=enc) as file:
        reader = csv.DictReader(file,delimiter=delim)
        
        freq_dic = {}
        for record in reader:
            value = record[column_name]
            if value == "N/A" or value.strip() == "":
                #print('Encontre N/A ...')
                continue
            if value not in freq_dic:
                freq_dic[value] = 0
            freq_dic[value] += 1
                
    return freq_dic
    

def ret_column_summary_by_type(route, delim, enc, column_name, column_type):
    """
    Computes summary statistics for a specified column based on its declared type
    in a delimited file.

    Args:
        route (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        enc (str): Encoding of the file.
        column_name (str): Name of the column to analyze.
        column_type (str): Type of the column ("numeric", "coordinate", or "text").

    Returns:
        dict[str, float | int]: Dictionary containing the computed metrics depending
        on the column type.

        - For "numeric":
            {
                "min": float,
                "max": float,
                "avg": float
            }

        - For "coordinate":
            {
                "min": float,
                "max": float
            }

        - For "text":
            {
                "min_length": int,
                "max_length": int
            }

        Returns -1 if the specified column does not exist or if the column type is invalid.
    """

    with open(route,encoding=enc) as file:
        reader = csv.DictReader(file,delimiter=delim)
        
        match column_type:
            case "numeric":
                max_val = -1
                min_val = 10000                    
                total = 0
                for i,record in enumerate(reader, start=1):
                    value = int(record[column_name])
                    if value > max_val:
                        max_val = value
                    if value < min_val:
                        min_val = value
                    total += value
                return {
                    "min":min_val,
                    "max":max_val,
                    "avg":round(total / i,2)
                }
            case "coordinate":
                max_val = -1
                min_val = 10000                    
                total = 0
                for i,record in enumerate(reader):
                    value = float(record[column_name])
                    if value > max_val:
                        max_val = value
                    if value < min_val:
                        min_val = value
                return {
                    "min":min_val,
                    "max":max_val,
                }
            case "text":
                len_min = 10000
                len_max = -1
                for record in reader:
                    value = record[column_name]
                    if value != "N/A" and value.strip() != "":
                        #print(value)
                        if len(value) > len_max:
                            len_max = len(value)
                        if len(value) < len_min:                                
                            len_min = len(value)
                return {
                    "min_length":len_min,
                    "max_length":len_max,
                }
            case _:
                return -1
                
#MODULO MODIFICADO PARA LA PARTE 2
def ret_fully_null_columns(df):
    """
    Identifies columns whose values are completely null, excluding "N/A" and empty strings.

    Args:
        df (pd.DataFrame): The DataFrame to be analyzed.

    Returns:
        list[str]: A list of column names that are entirely empty across all records.
    """

    df_a = df.replace(["","N/A"], np.nan)

    null_columns = df_a.columns[df.isna().all()].tolist()

    return null_columns

#MODULO PARA PARTE 2
def get_single_value_columns(df: pd.DataFrame) -> list:
    """
    Identifies and returns a list of columns in a DataFrame that contain 
    exactly one unique value across all rows.

    This function is useful for data cleaning, as columns with a single 
    constant value usually do not provide meaningful variance for analysis 
    or filtering.

    Args:
        df (pd.DataFrame): The pandas DataFrame to be analyzed.

    Returns:
        list: A list of column names (strings) that have exactly one unique value.
    """
    
    unique_counts = df.nunique()
    #st.text(unique_counts)
    
    single_value_cols = unique_counts[unique_counts == 1].index.tolist()
    
    return single_value_cols