import csv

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
    Identifies columns that contain missing or empty values in a delimited file.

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
                if value.strip() == "":
                    columns_with_none.add(header[i])
            if len(header) == len(columns_with_none):    #SE SALE SI EN TODAS LAS COLUMNAS SE ENCONTRO VALOR NULO
                break
            
    return columns_with_none
