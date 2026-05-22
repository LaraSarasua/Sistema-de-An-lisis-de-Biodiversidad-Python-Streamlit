import streamlit as st
from pathlib import Path
import sys

ruta_base=Path(__file__).resolve().parent.parent
sys.path.append(str(ruta_base/"src"))

import utils
import reading
import register
import utilstreamlit

p1 = st.Page("pages/01_main.py", title="Inicio")
p2 = st.Page("pages/02_system_operations.py", title="Estado del Sistema")
p3 = st.Page("pages/03_search.py", title="Búsqueda")
p4 = st.Page("pages/04_visualization.py", title="Visualización")
p5 = st.Page("pages/05_records_management.py", title="Gestión de registros")

pg = st.navigation([p1, p2, p3, p4, p5])

utilstreamlit.select_dataset_sidebar()

st.sidebar.divider()

route=utils.get_path(st.session_state["current_dataset"])
date=register.return_date()

st.sidebar.write(f"Dataset seleccionado: {st.session_state["current_dataset"]}")

if route!=None:
 delim=utils.get_delim(st.session_state["current_dataset"])
 amount=reading.ret_record_count(route,delim,"utf-8")
 st.sidebar.write(f"Cantidad de registros: {amount}")
else:
   st.sidebar.write("No hay informacion sobre este Dataset")
  

st.sidebar.write(f"Fecha y hora: {date}")

pg.run()
