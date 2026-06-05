import csv
from pathlib import Path
from datetime import datetime
import streamlit as st
import pandas as pd
import register

BASE_DIR = Path(__file__).resolve().parent.parent

##rutas para generar procesados

route_iadiza = BASE_DIR / "processed_datasets" / "iadiza.csv"
route_inaturalist = BASE_DIR / "processed_datasets" / "inaturalist.csv"
route_xeno = BASE_DIR / "processed_datasets" / "xeno.csv"


def temporal_coverage_summary(route, delim, enc):
    """
    Computes the temporal coverage of Iadiza dataset by identifying the earliest
    and latest dates present in a specified date column.

    Args:
        route (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        enc (str): Encoding of the file.

    Returns:
        dict: A dictionary containing the minimum and maximum dates found in the dataset.
    """
    min_date = None
    max_date = None
    with open(route, encoding=enc) as file:
        reader = csv.DictReader(file, delimiter=delim)
        for row in reader:
            date_str = row.get("modified")
            if date_str:
                date_str = date_str.split("T")[0]
                try:
                    date = datetime.strptime(date_str, "%Y-%m-%d").date()
                    if min_date is None or date < min_date:
                        min_date = date
                    if max_date is None or date > max_date:
                        max_date = date
                except ValueError:
                    continue

    return {"min_date": min_date, "max_date": max_date}


def generate_output_name(input_path):
    """
    Generates a new file name based on the original one,
    adding '_filtered' before the extension.
    """

    input_path = Path(input_path)
    name = input_path.name

    if "." in name:
        base, extension = name.split(".", 1)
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


def ret_first_dictrecord(route, delim, enc):
    """
    Reads the first record of a file and returns it as a dictionary.

    Args:
        route (str): Path to the file.
        delim (str): Delimiter used to separate values in the file.
        enc (str): Encoding of the file.
    Returns:
        dict: The first record of the file as a dictionary.
    """
    with open(route, encoding=enc) as file:
        reader = csv.DictReader(file, delimiter=delim)
        next(reader)
        first_dictrecord = next(reader)
    return first_dictrecord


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


def ret_coordinateuncertaintyinmeters_column(route, delim, enc):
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


def get_all_raw_paths():
    """
    Retrieves the paths of all raw datasets.

    Returns:
        dict: A dictionary containing the paths of all raw datasets.
    """
    return {
        "Iadiza": BASE_DIR
        / "raw_datasets"
        / "Colección Ornitológica del IADIZA-CCT CONICET Mendoza IADIZA-COI"
        / "occurrence.txt",
        "Inaturalist": BASE_DIR
        / "raw_datasets"
        / "inaturalist-filtered"
        / "observations.csv",
        "Xeno-canto": BASE_DIR
        / "raw_datasets"
        / "xeno-canto-bird-sounds-filtered"
        / "Occurrence.txt",
    }


def get_path_delim(name_dataset, use_raw=False):
    """
    Returns the path and delimiter associated with the selected
    dataset if the file exists. Support both raw and processed datasets.

    Args:
        name_dataset (str): Dataset selected by the user.
        use_raw (bool): If True, returns the raw dataset path.
                         If False, returns the processed dataset path.

    Returns:
        tuple[Path | None, str | None]:
            - Path of the processed dataset file.
            - Dataset delimiter.

            Returns (None, None) if the file does not exist.
    """

    dic_dataset = {
        "Iadiza": {
            "path": route_iadiza,
            "raw_route": BASE_DIR
            / "raw_datasets"
            / "Colección Ornitológica del IADIZA-CCT CONICET Mendoza IADIZA-COI"
            / "occurrence.txt",
            "delim_raw": "\t",
            "delim_proccesed": ",",
        },
        "Inaturalist": {
            "path": route_inaturalist,
            "raw_route": BASE_DIR
            / "raw_datasets"
            / "inaturalist-filtered"
            / "observations.csv",
            "delim_raw": ",",
            "delim_proccesed": ",",
        },
        "Xeno-canto": {
            "path": route_xeno,
            "raw_route": BASE_DIR
            / "raw_datasets"
            / "xeno-canto-bird-sounds-filtered"
            / "Occurrence.txt",
            "delim_raw": ",",
            "delim_proccesed": ",",
        },
    }

    route_type = "raw_route" if use_raw else "path"
    delim_type = "delim_raw" if use_raw else "delim_proccesed"

    if dic_dataset[name_dataset][route_type].exists():

        path = dic_dataset[name_dataset][route_type]
        delim = dic_dataset[name_dataset][delim_type]
        return path, delim

    return None, None


def clean_name(route):
    """
    Determines the dataset name based on the file path or filename.

    The function identifies known datasets by searching for keywords in the
    provided path and returns a standardized dataset name.

    Args:
        route (str | pathlib.Path): File path or filename to analyze.

    Returns:
        str: Dataset name ("Iadiza", "iNaturalist", or "Xeno-canto").
    """
    clean = str(route).lower()

    if "iadiza" in clean:
        return "Iadiza"
    elif "naturalist" in clean:
        return "iNaturalist"
    else:
        return "Xeno-canto"


def return_operation(route, operation, state="", cant=0):
    """
    Creates a dictionary containing information about an executed operation.

    The generated record includes the current date, the dataset involved,
    the operation name, the number of affected records, and the operation
    status.

    Args:
        route (str | pathlib.Path): Path used to identify the dataset.
        operation (str): Name or description of the operation performed.
        state (str, optional): Operation status. Defaults to an empty string.
        cant (int, optional): Number of affected records. Defaults to 0.

    Returns:
        dict: Dictionary containing the operation metadata.
    """
    record = {
        "fecha": register.return_date(),
        "dataset": clean_name(route),
        "operacion": operation,
        "cantidad": cant,
        "estado": state,
    }
    return record
