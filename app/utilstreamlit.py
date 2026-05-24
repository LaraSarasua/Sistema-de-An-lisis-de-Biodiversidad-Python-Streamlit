import streamlit as st
import csv
from pathlib import Path

ruta_base = Path(__file__).parent.parent
log_path = ruta_base / "logs" / "operations.log"


header = ["Fecha", "Dataset", "Operación", "Cantidad", "Estado"]

def select_dataset_sidebar():
    """
    Creates a sidebar selector for choosing the active dataset.

    The selected dataset is stored in Streamlit session_state
    using the key "current_dataset", allowing the selection
    to persist between pages during the session.
    """

    names_datasets = ["Iadiza", "Inaturalist", "Xeno-canto"]

    if "current_dataset" not in st.session_state:
      st.session_state["current_dataset"] = names_datasets[0]
    
    dataset_selected = st.sidebar.radio(
        "Seleccioná un dataset",
        names_datasets,
        )

    st.session_state["current_dataset"] = dataset_selected



def count_log(path):


  """
Counts the number of records in a log file.

Args:
    path (str | Path): Path to the log file.

Returns:
    int: Total number of records found in the log file.
"""

  with open(path,"r",encoding="utf-8")as file:    
       reader=csv.reader(file,delimiter="|")
       return sum(1 for _ in reader)