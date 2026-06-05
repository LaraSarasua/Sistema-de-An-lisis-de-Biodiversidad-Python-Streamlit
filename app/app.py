import streamlit as st
from pathlib import Path
import sys

ruta_base = Path(__file__).resolve().parent.parent
sys.path.append(str(ruta_base / "src"))

import utils
import reading
import register
import utilstreamlit

p1 = st.Page("pages/01_main.py", title="Inicio")
p2 = st.Page("pages/02_system_operations.py", title="Estado del Sistema")
p3 = st.Page("pages/03_search.py", title="Búsqueda")
p4 = st.Page("pages/04_visualization.py", title="Visualización")
p5 = st.Page("pages/05_management.py", title="Gestión de registros")
p6 = st.Page("pages/06_exploration.py", title="Exploración")
p7 = st.Page("pages/07_data_sheet.py", title="Ficha de datos")
pg = st.navigation([p1, p2, p3, p4, p5, p6, p7], position="hidden")

st.sidebar.title("Navegación")
st.sidebar.page_link(p1)
st.sidebar.page_link(p2)
st.sidebar.page_link(p3)
st.sidebar.page_link(p4)
st.sidebar.page_link(p5)
st.sidebar.page_link(p6)

st.sidebar.divider()
if pg.title not in ["Exploración", "Ficha de datos"]:
    utilstreamlit.select_dataset_sidebar()

    st.sidebar.divider()

    route, delim = utils.get_path_delim(st.session_state["current_dataset"])
    date = register.return_date()

    # si existe el procesado lo evalua sino hace la evaluacion del dataset original
    if route != None:
        amount = reading.ret_record_count(route, delim, "utf-8")

    else:
        route, delim = utils.get_path_delim(
            st.session_state["current_dataset"], use_raw=True
        )
        amount = reading.ret_record_count(route, delim, "utf-8")

    st.sidebar.write(f"Dataset seleccionado: {st.session_state["current_dataset"]}")

    st.sidebar.write(f"Cantidad de registros: {amount}")

    st.sidebar.write(f"Fecha y hora: {date}")

pg.run()
