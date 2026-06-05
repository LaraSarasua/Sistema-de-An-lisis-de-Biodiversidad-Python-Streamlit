import streamlit as st
import sys
from pathlib import Path

base_path = Path(__file__).resolve().parent.parent
sys.path.append(str(base_path))
from utilstreamlit import generate_dataframe

from modules.visualization_mods import geography, date, taxonomy, null, datasets

st.title("Visualización")

dataset_name = st.session_state.get("current_dataset", "Iadiza")
df = generate_dataframe(dataset_name)

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    [
        "Distribución Geografíca",
        "Evolución Temporal",
        "Taxonomía",
        "Completitud de Datos",
        "Comparativa",
    ]
)

with tab1:
    st.subheader("Distribución geográfica de los registros")
    geography.geographic_stats(df)

with tab2:
    st.subheader("Distribución de registros por año")
    date.records_per_year(df)

with tab3:
    st.subheader("Distribución de registros por nivel taxonómico")
    taxonomy.taxonomy_distribution(df)

with tab4:
    st.subheader("Porcentaje de registros no nulos por columna")
    null.no_null_records(df)

with tab5:
    st.subheader("Tabla Comparativa de Datasets")
    datasets.compare_datasets(base_path.parent)
