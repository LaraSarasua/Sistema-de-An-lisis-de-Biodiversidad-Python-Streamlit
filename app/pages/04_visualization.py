import streamlit as st
import pandas as pd
import plotly.express as px
import sys
from pathlib import Path

ruta_base = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(ruta_base))
from utilstreamlit import generate_dataframe

st.title("Visualización")

dataset_name = st.session_state.get("current_dataset", "Iadiza") 
df = generate_dataframe(dataset_name)

st.subheader("Distribución de registros por localidad")

translations = {
    "country": "País",
    "countryCode": "Código de País",
    "stateProvince": "Provincia / Estado",
    "locality": "Localidad"
}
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
        st.warning("No se encontraron columnas geográficas válidas.")
    else:
        column = st.selectbox(
            "Seleccione un grupo de columnas: ",
            available_columns,
            format_func=lambda col: translations.get(col, col)
        )

        max_items = df[column].nunique(dropna=True)
        if max_items == 0:
            st.info(f"La columna '{column}' está vacía en este dataset.")
            nombre = translations.get(column, column)
            st.info(f"La columna '{nombre}' está vacía en este dataset.")
        else:
            valor_por_defecto = min(10, max_items)
            nombre = translations.get(column, column)

            cant_items = st.slider(
                f"Cantidad a mostrar: ", 
                min_value=0,
                max_value=max_items, 
                value=valor_por_defecto
            )

            grouped = (
                df[column]
                .value_counts()
                .head(cant_items)
                .reset_index(name="count") 
            )

            fig = px.bar(
                grouped,
                x=column,
                y="count",
                title=f"Top {cant_items} valores en {nombre}",
                labels={
                    column: nombre,
                    "count": "Número de registros" 
                }
            )

            st.plotly_chart(fig, width="stretch")
else:
    st.warning("El dataset seleccionado no se encuentra.")