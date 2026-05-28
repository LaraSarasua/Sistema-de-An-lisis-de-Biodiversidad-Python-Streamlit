import streamlit as st
import pandas as pd
import plotly.express as px
import sys
import utilstreamlit
from pathlib import Path

base_path = Path(__file__).resolve().parent.parent.parent
sys.path.append(str(base_path))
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
    df_clean, valid_countries_count = utilstreamlit.clean_and_count_countries(df)
            
    possible_columns = []
    if valid_countries_count > 1:
        possible_columns = ["country", "countryCode", "stateProvince", "locality"]
    else:
        possible_columns = ["stateProvince", "locality"]
      
    available_columns = []
    for col in possible_columns:
        if col in df_clean.columns:
            available_columns.append(col)

    if len(available_columns) == 0:
        st.warning("No se encontraron columnas geográficas válidas.")
    else:
        selected_column = st.selectbox(
            "Seleccione un grupo de columnas: ",
            available_columns,
            format_func=lambda col: translations.get(col, col)
        )

        max_items = df_clean[selected_column].nunique(dropna=True)
        
        if max_items == 0:
            translated_name = translations.get(selected_column, selected_column)
        else:
            default_value = min(10, max_items)
            translated_name = translations.get(selected_column, selected_column)

            items_amount = st.slider(
                "Cantidad a mostrar: ", 
                min_value=1,
                max_value=max_items, 
                value=default_value
            )

            grouped = (
                df_clean[selected_column]
                .value_counts()
                .head(items_amount)
                .reset_index(name="count") 
            )

            fig = px.bar(
                grouped,
                x=selected_column,
                y="count",
                title=f"Top {items_amount} valores en {translated_name}",
                labels={
                    selected_column: translated_name,
                    "count": "Número de registros" 
                }
            )

            st.plotly_chart(fig, width="stretch")
else:
    st.warning("El dataset seleccionado no se encuentra.")