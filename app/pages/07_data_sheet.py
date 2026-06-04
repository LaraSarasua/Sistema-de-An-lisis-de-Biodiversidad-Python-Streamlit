import sys
import pandas as pd
import utilstreamlit
import streamlit as st

import folium
from streamlit_folium import st_folium


from pathlib import Path
base_path = Path(__file__).resolve().parent.parent.parent

list_value = []
color_list = ["blue", "green", "orange", "red", "purple"]
attr = (
    '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> '
    'contributors, &copy; <a href="https://cartodb.com/attributions">CartoDB</a>'
)
tiles = "https://wms.ign.gob.ar/geoserver/gwc/service/tms/1.0.0/capabaseargenmap@EPSG%3A3857@png/{z}/{x}/{-y}.png"
mapa = folium.Map(  location=(-33.457606, -65.346857), 
                 control_scale=True,    
                 zoom_start=5,     
                 name='es',     
                 tiles=tiles,      
                 attr=attr    )
if "current_dataset"in st.session_state:
    dataset = st.session_state["current_dataset"]

    @st.cache_data
    def load_multimedia(route, delim, column_id):
        """
        Loads a multimedia dataset from a CSV file and converts the specified
        identifier column to string type.

        The loaded DataFrame is cached using Streamlit to avoid reloading the file
        on subsequent calls with the same arguments.

        Args:
            route (str): Path to the CSV file.
            delim (str): Delimiter used in the file.
            column_id (str): Name of the column containing record identifiers.

        Returns:
            pandas.DataFrame: The loaded dataset with the identifier column
            converted to strings. Returns an empty DataFrame if the file is not
            found.
        """
        try:
            df = pd.read_csv(route, sep=delim)
            df[column_id] = df[column_id].astype(str)
            return df
        except FileNotFoundError:
            return pd.DataFrame() 

    if dataset == "Inaturalist":
        route_multimedia = Path(base_path) / "raw_datasets" / "inaturalist-filtered" / "media.csv"
        col_id = "id"
        col_url = "identifier"
        delim = ","
        lat = "decimalLatitude"
        lon = "decimalLongitude"

    elif dataset == "Xeno-canto":
        route_multimedia = Path(base_path) / "raw_datasets" / "xeno-canto-bird-sounds-filtered" / "Multimedia.txt"
        col_id = "CoreId"
        col_url = "Identifier"
        delim = ","
        lat = "latitudeDecimal"
        lon = "longitudeDecimal"

    else:
        st.warning("El dataset no posee coordenadas geográficas.")
        if st.button("Volver a la búsqueda"):

            st.switch_page(
                "pages/03_search.py"
            )
        st.stop()

    def selected_column(df):
        """
        Displays a Streamlit select box that allows the user to choose a column
        from a DataFrame.

        Args:
            df (pandas.DataFrame): DataFrame whose columns will be displayed as
            selectable options.

        Returns:
            str: Name of the column selected by the user.
        """
        column = st.selectbox(
            "Seleccione columna",
            df.columns
        )

        return column

    def get_color(value):
        """
        Returns the color associated with a given value.

        If the value is present in `list_value`, the function returns the
        corresponding color from `color_list`. If the value is not found,
        it returns "gray".

        Args:
            value: Value for which the associated color is requested.

        Returns:
            str: Associated color name or "gray" if the value is not present
            in `list_value`.
        """
        if value not in list_value:
            return "gray"

        index = list_value.index(value)

        return color_list[index % len(color_list)]

    def add_marker(row):
        """
        Adds a marker to a Folium map using information from a dataset row.

        The marker is placed at the coordinates specified by the latitude and
        longitude columns, colored according to the value of the selected column,
        and includes a popup with record information and a tooltip showing the
        record identifier.

        Args:
            row (pandas.Series): Dataset row containing the data required to
            create the marker.

        Returns:
            None
        """
        color = get_color(row[colum])

        folium.Marker(
            [row[lat],
            row[lon]],
            icon=folium.Icon(color=color),
            popup= utilstreamlit.get_popup_info(row),
            tooltip=str(row["id"])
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

    col_mapa, col_ficha = st.columns([6, 4])

    with col_mapa:
        map_data = st_folium(mapa) 
        st.write(f"Cantidad de registros excluidos del mapa: {amount_original_df - amount_filtered_df}")
        
            
    with col_ficha:
        # Punto D, mostrar multimedia
        if map_data and map_data.get("last_object_clicked_tooltip"):
            record_id = map_data["last_object_clicked_tooltip"]
            st.subheader("Información Multimedia")

            df_multi = load_multimedia(route_multimedia, delim, col_id)
            if df_multi.empty:
                st.error(f"No se encontró el archivo multimedia para {dataset}.")
            else:
                files = df_multi[df_multi[col_id] == str(record_id)]

                if files.empty:
                    st.info("No hay archivos multimedia para esta observación.")
                else:
                    for index, file in files.iterrows():
                        url = file[col_url]
                        formato = str(file.get("format","")).lower()

                        if dataset == "Xeno-canto":
                            if "image" in formato or ".png" in url.lower() or ".jpg" in url.lower():
                                continue
                            elif "audio" in formato or ".mp3" in url.lower() or ".wav" in url.lower():
                                st.audio(url)
                        if dataset == "Inaturalist":
                            st.image(
                                url,
                                use_container_width=True
                            )                            
if st.button("Volver a la búsqueda"):

            st.switch_page(
                "pages/03_search.py"
            )               