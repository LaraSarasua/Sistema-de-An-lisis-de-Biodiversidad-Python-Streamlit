import sys
import pandas as pd
import utilstreamlit
import streamlit as st

import folium
from streamlit_folium import st_folium


list_value = []
color_list = ["blue", "green", "orange", "red", "purple"]


mapa = folium.Map(
    location=[-33.457606, -65.346857],
    zoom_start=5
)


dataset = st.session_state["current_dataset"]

if dataset == "Inaturalist":

    lat = "decimalLatitude"
    lon = "decimalLongitude"

elif dataset == "Xeno-canto":

    lat = "latitudeDecimal"
    lon = "longitudeDecimal"

else:

    st.warning("El dataset no posee coordenadas geográficas.")
    st.stop()

def selected_column(df):
    column = st.selectbox(
        "Seleccione columna",
        df.columns
    )

    return column


def get_color(value):

    if value not in list_value:
        return "gray"

    index = list_value.index(value)

    return color_list[index % len(color_list)]


def add_marker(row):

    color = get_color(row[colum])

    folium.Marker(
        [row[lat],
         row[lon]],
        icon=folium.Icon(color=color),
        popup= utilstreamlit.get_popup_info(row)
    ).add_to(mapa)


st.title("🌎 Ficha de datos")


# Recibe la información de los resultados de la búsqueda.
if (
    "filtered_df" in st.session_state
    and
    not st.session_state["filtered_df"].empty
):

    df = st.session_state["filtered_df"].copy()

else:

    st.warning(
        "No hay resultados de búsqueda para mostrar."
    )

    st.stop()


# Convierto coordenadas a números.
# Los valores no convertibles quedan como NaN.
df[lat] = pd.to_numeric(
    df[lat],
    errors="coerce"
)

df[lon] = pd.to_numeric(
    df[lon],
    errors="coerce"
)


# Elimino filas con coordenadas nulas.
df_map = df.dropna(
    subset=[
        lat,
        lon
    ]
)


# Filtro coordenadas inválidas.
df_map = df_map[
    (df_map[lat] >= -90)
    &
    (df_map[lat] <= 90)
    &
    (df_map[lon] >= -180)
    &
    (df_map[lon] <= 180)
]


amount_original_df = len(df)

amount_filtered_df = len(df_map)


colum = selected_column(df_map)


list_value = list(
    df_map[colum]
    .dropna()
    .unique()
)


df_map.apply(add_marker, axis=1)


st_folium(mapa)


st.write(
    f"Cantidad de registros excluidos del mapa: {amount_original_df - amount_filtered_df}"
)


if st.button("Volver a la búsqueda"):

    st.switch_page(
        "pages/03_search.py"
    )