import streamlit as st
from pathlib import Path
import csv

ruta_base = Path(__file__).resolve().parent.parent.parent
log_path = ruta_base / "logs" / "operations.log"

st.title("Operations Logs")

rows = []

header = ["Fecha", "Dataset", "Operación", "Cantidad", "Estado"]

with open(log_path, "r", encoding="utf-8") as file:
    reader = csv.reader(file, delimiter="|")

    for row in reader:
        row_clean = [elem.strip() for elem in row]

      
        row_clean = row_clean + [""] * (5 - len(row_clean))  # completa si falta estado

        rows.append(row_clean)

st.table([header] + rows)
