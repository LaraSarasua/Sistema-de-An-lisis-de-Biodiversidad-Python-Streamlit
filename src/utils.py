import csv
from pathlib import Path

file_route = Path("..") / "raw_datasets" / "Colección Ornitológica del IADIZA-CCT CONICET Mendoza IADIZA-COI" / "occurrence.txt"
delimiter = "\t"
encoding = "UTF-8"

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

print(temporal_coverage_summary(file_route, delimiter, encoding))
#Imprime {'min_date': '2001-09-14', 'max_date': '2016-09-15'}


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


