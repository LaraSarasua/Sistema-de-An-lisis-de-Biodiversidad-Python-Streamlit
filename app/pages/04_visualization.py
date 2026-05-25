import streamlit as st
import pandas as pd
import plotly.express as px
from src.utils import choose_dataset
from pathlib import Path

st.title("P4 - Visualization")

dataset_name, file_route, delimiter, encoding = choose_dataset()

df = pd.read_csv(file_route, delimiter=delimiter, encoding=encoding)

st.subheader("3.A - Distribution of Records by Country")

if "country" in df.columns:
    column = "country"
elif "countryCode" in df.columns:
    column = "contryCode"
else:
    column = None

if column is not None:

    cant_countrys = st.slider(
        "Elija la cantidad de paises que desea ver: "
        min_value = 1,
        max_value = 20,
        value = 10
    )


    country_counts = (
        df[column]
        .dropna()
        .value_counts()
        .head(cant_countrys)
        .reset_index())

    country_counts.columns = ["Country", "Records"]

    fig = px.bar(
        country_counts,
        x="Country",
        y="Records",
        color="Country",
        title="Distribution of records by country",
        labels={
            "Country":"Country",
            "Records": "Number of records"
        }
    )

    st.plotly_chart(fig, use_container_width=True)
else:
    st.warning("El dataset seleccionado no tiene columna de pais....")