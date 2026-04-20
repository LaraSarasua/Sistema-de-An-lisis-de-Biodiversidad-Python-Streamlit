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
    max_year = 0
    max_month = 0
    max_day = 0
    min_year = 9999
    min_month = 12
    min_day = 31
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
                    if date_str != "":
                            date = date_str.split("T")[0]
                            year, month, day = date.split("-")
                            year = int(year)
                            month = int(month)
                            day = int(day)

                            if (year > max_year) or ((year == max_year and month > max_month)) or ((year == max_year and month == max_month and day > max_day)):
                                max_year = year
                                max_month = month
                                max_day = day


                            if (year < min_year) or ((year == min_year and month < min_month)) or ((year == min_year and month == min_month and day < min_day)):
                                min_year = year
                                min_month = month
                                min_day = day

    return {"min_date": f"{min_year}-{min_month:02d}-{min_day:02d}", "max_date": f"{max_year}-{max_month:02d}-{max_day:02d}"}

print(temporal_coverage_summary(file_route, delimiter, encoding))
#Imprime {'min_date': '2001-09-14', 'max_date': '2016-09-15'}
