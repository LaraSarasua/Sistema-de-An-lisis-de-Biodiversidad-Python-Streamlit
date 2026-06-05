import streamlit as st
import csv
import utilstreamlit
import datetime as dt
from pathlib import Path


def calculate_metrics():
    metrics = {"INSERT": 0, "UPDATE": 0, "DELETE": 0, "ERROR": 0}

    with open(utilstreamlit.log_path, "r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter="|")

        for row in reader:
            row_clean = [elem.strip() for elem in row]

            if len(row_clean) > 2:
                operation = row_clean[2]

                if operation in metrics:
                    metrics[operation] += 1

            if len(row_clean) > 4 and row_clean[4] == "ERROR":
                metrics["ERROR"] += 1
    return metrics


st.title("📋 Operations Logs")

if not Path(utilstreamlit.log_path).exists():
    st.warning("Todavía no existe el archivo de logs.")
    st.stop()


metrics = calculate_metrics()

m1, m2, m3, m4 = st.columns(4)

with m1:
    st.metric("Inserciones", metrics["INSERT"])

with m2:
    st.metric("Actualizaciones", metrics["UPDATE"])

with m3:
    st.metric("Eliminaciones", metrics["DELETE"])

with m4:
    st.metric("Errores", metrics["ERROR"])


if "page" not in st.session_state:
    st.session_state["page"] = 0

page_size = 10

page = st.session_state["page"]

start = page * page_size
end = start + page_size
page_rows = []


def valid_row(row_clean, filter, dates_filter):

    # filtro por operación
    if filter == "Seleccione porfavor":
        valid_op = True
    else:
        try:
            valid_op = row_clean[4] == filter
        except IndexError:
            valid_op = row_clean[2] == filter

    # filtro por fecha
    valid_date = True  # si no hay fechas pasa siempre
    if len(dates_filter) == 2:
        try:
            date = dt.datetime.strptime(row_clean[0], "%Y-%m-%d %H:%M:%S").date()
            valid_date = dates_filter[0] <= date <= dates_filter[1]
        except:
            valid_date = False

    return valid_op and valid_date


def get_rows(start, end, filter, dates_filter):
    with open(utilstreamlit.log_path, "r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter="|")
        filtered_count = 0
        ##guardo en ram solo  las 10 filas que corresponden a la pagina
        for i, row in enumerate(reader):

            if filtered_count < start:
                filtered_count += 1
                continue
            if filtered_count >= end:
                break
            row_clean = [elem.strip() for elem in row]
            if valid_row(row_clean, filter, dates_filter):
                row_clean = row_clean + [""] * (5 - len(row_clean))
                page_rows.append(row_clean)
                filtered_count += 1
    return page_rows


with st.expander("Ver filtros"):
    st.selectbox(
        "Seleccione un tipo de operación para filtrar",
        ["Seleccione porfavor", "INSERT", "UPDATE", "DELETE", "ERROR"],
        key="filtro",
    )
    dates_filter = st.date_input("Seleccione un rango de fechas para filtrar", [])

filter = st.session_state.filtro

st.table([utilstreamlit.header] + get_rows(start, end, filter, dates_filter))


def count_filtered(filter, dates_filter):
    count = 0
    with open(utilstreamlit.log_path, "r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter="|")
        for row in reader:
            row_clean = [elem.strip() for elem in row]
            if valid_row(row_clean, filter, dates_filter):
                count += 1
    return count


amount = count_filtered(filter, dates_filter)

total_page = (amount + page_size - 1) // page_size

c1, c2, c3 = st.columns(3)

with c1:
    if st.button("⬅️") and st.session_state["page"] > 0:
        st.session_state["page"] -= 1
        st.rerun()
with c2:
    st.write(f"Pagina {st.session_state['page']+1} de {total_page}")
with c3:
    if st.button("➡️") and st.session_state["page"] < total_page - 1:
        st.session_state["page"] += 1
        st.rerun()
