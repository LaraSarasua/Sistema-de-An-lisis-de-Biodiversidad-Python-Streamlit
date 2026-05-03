import streamlit as st

p1 = st.Page("pages/01_main.py", title="Inicio")
p2 = st.Page("pages/02_system_operations.py", title="Estado del Sistema")
p3 = st.Page("pages/03_search.py", title="Búsqueda")
p4 = st.Page("pages/04_visualization.py", title="Visualización")

pg = st.navigation([p1, p2, p3, p4])

pg.run()