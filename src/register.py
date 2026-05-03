from datetime import datetime
from pathlib import Path

base_route = Path().absolute().parent.parent
arch_route = Path(base_route) / "logs"/ "operations.log"

def return_date():
    date = datetime.now()
    date_frmt = date.strftime("%Y-%m-%d %H:%M:%S")
    return date_frmt


def register_operation(dataset, operation, cant):
    """
    Logs the details of an operation performed on a dataset 
    into the operations log file.

    Args:
        dataset (str): The name of the dataset being modified (e.g., 'iNaturalist').
        operation (str): The type of operation executed (e.g., 'INSERT', 'DELETE', 'UPDATE').
        cant (int): The number of records affected by the operation.

    Returns:
        None: This function does not return any value.
    """
    time = return_date()
    msg_log = f"{time} | {dataset} | {operation} | {cant} registros\n"
    
    with open(arch_route, "a", encoding="utf-8") as file:
        file.write(msg_log)
