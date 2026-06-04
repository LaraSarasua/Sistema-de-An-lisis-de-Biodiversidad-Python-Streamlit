from datetime import datetime
from pathlib import Path

base_route = Path(__file__).resolve().parent.parent
arch_route = base_route / "logs"/ "operations.log"

def return_date():
    """
    Returns the current date and time as a formatted string.

    The date is formatted using the pattern "YYYY-MM-DD HH:MM:SS".

    Returns:
        str: Current date and time in the format
        "YYYY-MM-DD HH:MM:SS".
    """
    date = datetime.now()
    date_frmt = date.strftime("%Y-%m-%d %H:%M:%S")
    return date_frmt


def register_operation(record):
    """
    Logs the details of an operation performed on a dataset 
    into the operations log file.

    Args:
        record (dict) : A dictionary containing the values for the log message.
    Returns:
        None: This function does not return any value.
    """

    time = record["fecha"]
    dataset = record["dataset"]
    op = record["operacion"]
    cant_records = record["cantidad"]
    state = record["estado"]

    if state == "ERROR":
        msg_log = f"{time} | {dataset} | {op} | {cant_records} {'Registro' if cant_records == 1 else 'Registros'} | {state} \n"
    else:   
        msg_log = f"{time} | {dataset} | {op} | {cant_records} {'Registro' if cant_records == 1 else 'Registros'} \n"


    arch_route.parent.mkdir(parents=True, exist_ok=True)
    with open(arch_route, "a", encoding="utf-8") as file:
        file.write(msg_log)
