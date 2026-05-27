import streamlit as st
import pandas as pd
import plotly.express as px
import sys
from pathlib import Path
ruta_base = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(ruta_base))
from utilstreamlit import generate_dataframe


st.title("P4 - Visualization")

dataset_name = st.session_state["current_dataset"] 

df = generate_dataframe(dataset_name)

st.subheader("3.A - Distribution of Records by Country")

if df is not None:
    available_columns = []

    possible_columns = [
        "country",
        "countryCode",
        "stateProvince",
        "locality"
    ]

    for col in possible_columns:
        if col in df.columns:
            available_columns.append(col)

    if len(available_columns) == 0:
        st.warning("No se encontraron columnas validas.")
    else:
        column = st.selectbox(
            "Seleccione un grupo de columnas: ",
            available_columns
        )

        cant_countrys = st.slider(
            "Cantidad de paises a mostrar: ",
            min_value=1,
            max_value=20,
            value=10
        )

        grouped = (
            df[column]
            .value_counts()
            .head(cant_countrys)
            .reset_index()
        )

        grouped.columns = [column, "count"]

        fig = px.bar(
            grouped,
            x=column,
            y="count",
            title=f"Top {cant_countrys} values in {column}",
            labels={
                column: column,
                "count": "Numero de registos"
            }
        )

        st.plotly_chart(fig, use_container_width=True)
else:
    st.warning("El dataset seleccionado no se encuentra.")