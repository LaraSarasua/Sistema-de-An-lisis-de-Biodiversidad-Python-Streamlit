import csv
from pathlib import Path

def temporal_coverage_summary(route, delim, enc):
    """
    Computes the temporal coverage of Iadiza dataset by identifying the earliest
    and latest dates present in a specified date column.

    Args:
        route (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        enc (str): Encoding of the file.

    Returns:
       None
    """
    max_date = None
    min_date = None
    column_position = -1

    with open(route, encoding=enc) as file:
            reader = csv.reader(file, delimiter=delim)
            
            header = next(reader)
            for i,column in enumerate(header):
                if column == "modified":
                    column_position = i
                    break
            if column_position != -1:
                for record in reader:
                    date_str = record[column_position]
                    #print(date_str)
                    if date_str:
                            date = date_str.split("T")[0]
                            
                            if min_date is None or date < min_date:
                                 min_date = date

                            if max_date is None or date > max_date:
                                 max_date = date
                        

    return {"min_date": min_date, "max_date": max_date}

def generate_output_name(input_path):
    """
    Generates a new file name based on the original one,
    adding '_filtered' before the extension.
    """
    
    input_path = Path(input_path)
    name = input_path.name 

    if "." in name:
         base,extension = name.split(".", 1)
         new_name = base + "_filtered." + extension 
    else:
         new_name = name + "_filtered"
    
    return new_name


def ret_first_record(route, delim, enc):
    """
    Reads the first record of a file and returns it as a list of values.

    Args:
        route (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        enc (str): Encoding of the file.
    Returns:
        list: The first record of the file as a list of values.
    """
    with open(route, encoding=enc) as file:
        reader = csv.reader(file, delimiter=delim)
        next(reader) 
        first_record = next(reader)
    return first_record
    
def ret_first_date(route, delim, enc):
    """
    Reads the first record of a file and returns the value of the date column.
    Args:
        route (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        enc (str): Encoding of the file.
    Returns:
        str: The value of the date column in the first record.
    """
    with open(route, encoding=enc) as file:
        reader = csv.DictReader(file, delimiter=delim)
        first_record = next(reader)
        date = first_record.get("modified") or first_record.get("eventDate")
        date_final = date.split("T")[0] if date else None
        return date_final

def ret_first_countrycode(route, delim, enc):
    """
    Reads the first record of a file and returns the value of the country code column.
    Args:
        route (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        enc (str): Encoding of the file.
    Returns:
        str: The value of the country code column in the first record.
    """
    with open(route, encoding=enc) as file:
        reader = csv.DictReader(file, delimiter=delim)
        first_record = next(reader)
        countrycode = first_record.get("countryCode")
        return countrycode
    
def ret_coordinateUncertaintyInMeters_column(route, delim, enc):
    """
    Reads the header of a file and returns the number of column that contains
    the coordinate uncertainty in meters.

    Args:
        route (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        enc (str): Encoding of the file.

    Returns:
        int: The number of column that contains the coordinate uncertainty in meters.
    """
    with open(route, encoding=enc) as file:
        reader = csv.reader(file, delimiter=delim)
        header = next(reader)
        for i, column in enumerate(header):
            if column == "coordinateUncertaintyInMeters":
                return i