import streamlit as st
from pathlib import Path
import pandas as pd
import datetime
import sys

module_path = Path(__file__).resolve().parent.parent.parent / "src"


if str(module_path) not in sys.path:
    sys.path.append(str(module_path))

# st.text(module_path)
import utilstreamlit
import modifications
import utils


def clean_inputs_dataframe():
    """
    Clears search results and input widget values stored in Streamlit's session state.

    Removes the "search_resu" entry if it exists and deletes the predefined
    input-related keys from `st.session_state` to reset the search form.

    Returns:
        None
    """
    if "search_resu" in st.session_state:
        del st.session_state["search_resu"]

    delete_keys = [
        "text_input",
        "province_input",
        "country_input",
        "sc_names_input",
        "recorded_by_input",
    ]

    for key in delete_keys:
        if key in st.session_state:
            del st.session_state[key]


st.set_page_config(layout="wide")
st.title("Página de Búsqueda")


dataset_name = st.session_state["current_dataset"]

if "previous_dataset" not in st.session_state:
    st.session_state["previous_dataset"] = dataset_name


if st.session_state["previous_dataset"] != dataset_name:
    if "search_resu" in st.session_state:
        del st.session_state["search_resu"]

    st.session_state["previous_dataset"] = dataset_name


df_full = utilstreamlit.generate_dataframe(dataset_name)
columns_list = df_full.columns.to_list()

with st.expander("Búsqueda por texto libre", expanded=False):
    # EJERCICIO 2.A
    col1, col2 = st.columns(2)
    with col1:
        column = st.selectbox("Elige la columna: ", columns_list)
    with col2:
        text = st.text_input("Ingrese el texto a buscar:", key="text_input")

# EJERCICIO 2.B


# Valido antes (depende el dataset)
col_scientific_name = "scientificName" if "scientificName" in columns_list else None
col_recorded_by = "recordedBy" if "recordedBy" in columns_list else None
col_country = (
    "countryCode" if "countryCode" in columns_list else "country"
)  # Xeno tiene campo "country"
col_province = (
    "stateProvince" if "stateProvince" in columns_list else None
)  # Xeno NO tiene campo "stateProvince"
col_date = (
    "modified" if "modified" in columns_list else "eventDate"
)  # Xeno tiene campo "eventDate"

# st.text(columns_list)
# st.text(col_scientific_name)

if "search_resu" in st.session_state and not st.session_state["search_resu"].empty:
    df_options = st.session_state["search_resu"]
else:
    df_options = df_full

with st.expander("Búsqueda avanzada con filtros", expanded=False):
    col3, col4, col5 = st.columns(3)
    with col3:
        # Nombre científico (multiple, unicos y no nulos)
        scientific_name_list = (
            df_options[col_scientific_name].dropna().unique().tolist()
        )
        scientific_names = st.multiselect(
            "Nombre científico: ", scientific_name_list, key="sc_names_input"
        )

        # Observador (busqueda libre)
    with col4:
        recorded_by = st.text_input("Observador: ", key="recorded_by_input")

        # Pais (multiple, unicos y no nulos)
    with col5:
        country_list = df_options[col_country].dropna().unique().tolist()
        if "Xeno-canto" == dataset_name:
            countries = st.multiselect("País: ", country_list, key="country_input")
        else:
            countries = st.multiselect(
                "Código de país", country_list, key="country_input"
            )

    col6, col7 = st.columns(2)
    # Provincia (multiple, unicos y no nulos)
    with col6:
        if col_province:
            state_province_list = df_options[col_province].dropna().unique().tolist()
            state_provinces = st.multiselect(
                "Provincia: ", state_province_list, key="province_input"
            )
        else:
            state_provinces = []
        # Rango de fechas (con valores en dataset)
    with col7:
        # De String a DateObject
        df_options[col_date] = pd.to_datetime(
            df_options[col_date], errors="coerce", utc=True
        )
        modified_list = df_options[col_date].dropna().unique()
        if len(modified_list) > 0:
            min_date = modified_list.min().date()
            max_date = modified_list.max().date()
            modified = st.date_input(
                "Rango de fechas:",
                value=(min_date, max_date),
                min_value=min_date,
                max_value=max_date,
            )
        else:
            modified = st.date_input("Rango de fechas:")
        exclude_none_date = st.checkbox("Excluir registros sin fecha")


btn3, btn4 = st.columns(2)
with btn3:
    if st.button("Buscar y filtrar"):
        # funcion 5.A para busqueda libre
        filters_dict = {}
        if text:
            filters_dict[column] = text
        if recorded_by:
            filters_dict[col_recorded_by] = recorded_by

        records = modifications.search_records(df_full, filters_dict)
        df_resu = pd.DataFrame(records)

        # filtros
        if not df_resu.empty:
            if scientific_names:
                df_resu = df_resu[df_resu[col_scientific_name].isin(scientific_names)]

            if countries:
                df_resu = df_resu[df_resu[col_country].isin(countries)]

            if col_province and state_provinces:
                df_resu = df_resu[df_resu[col_province].isin(state_provinces)]

            if len(modified) == 2:
                first, last = modified
                first_ts = pd.to_datetime(first, utc=True)
                last_ts = pd.to_datetime(last, utc=True) + pd.Timedelta(
                    hours=23, minutes=59, seconds=59
                )

                df_resu[col_date] = pd.to_datetime(
                    df_resu[col_date], errors="coerce", utc=True
                )

                if exclude_none_date:
                    df_resu = df_resu[
                        (df_resu[col_date] >= first_ts) & (df_resu[col_date] <= last_ts)
                    ]
                else:
                    df_resu = df_resu[
                        (
                            (df_resu[col_date] >= first_ts)
                            & (df_resu[col_date] <= last_ts)
                        )
                        | df_resu[col_date].isna()
                    ]
        st.session_state["search_resu"] = df_resu

        st.rerun()


with btn4:
    st.button("Limpiar filtros", on_click=clean_inputs_dataframe)


st.divider()

if "search_resu" in st.session_state:
    df_resu = st.session_state["search_resu"]
    st.markdown(f"### Registros encontrados: `{len(df_resu)}`")
    with st.expander("Estadísticas", expanded=False):

        st.subheader("Estadisticas de la búsqueda")
        # Validacion de que la columna exista y variables no nulas
        unique_species = (
            df_resu[col_scientific_name].nunique()
            if col_scientific_name in df_resu.columns
            else 0
        )
        unique_countries = (
            df_resu[col_country].nunique() if col_country in df_resu.columns else 0
        )
        unique_provinces = (
            df_resu[col_province].nunique()
            if col_province and col_province in df_resu.columns
            else 0
        )
        unique_observers = (
            df_resu[col_recorded_by].nunique()
            if col_recorded_by and col_recorded_by in df_resu.columns
            else 0
        )

        met1, met2, met3, met4 = st.columns(4)
        with met1:
            st.metric(label="Cantidad de especies únicas:", value=unique_species)
        with met2:
            st.metric(label="Paises representados:", value=unique_countries)
        with met3:
            st.metric(label="Provincias representadas:", value=unique_provinces)
        with met4:
            st.metric(label="Observadores:", value=unique_observers)

        st.divider()

    if not df_resu.empty:
        col_decimal_latitude = (
            "decimalLatitude"
            if "decimalLatitude" in columns_list
            else "latitudeDecimal"
        )
        col_decimal_longitude = (
            "decimalLongitude"
            if "decimalLongitude" in columns_list
            else "longitudeDecimal"
        )
        primary_columns = [
            columns_list[0],
            col_scientific_name,
            col_country,
            col_date,
            col_province,
            col_recorded_by,
            col_decimal_latitude,
            col_decimal_longitude,
            "kingdom",
            "family",
            "sex",
            "references",
            "license",
        ]
        # Filtro las columnas (elimino las que no existen en el dataset seleccionado)
        primary_columns = [
            column
            for column in primary_columns
            if column is not None and column in df_resu.columns
        ]
        sort_col1, sort_col2 = st.columns(2)
        with sort_col1:
            sort = st.selectbox(
                "Ordenar resultados:",
                primary_columns,
                format_func=lambda x: utilstreamlit.TRANSLATIONS.get(x, x),
            )
        with sort_col2:
            order = st.selectbox("Orden:", ["Ascendente", "Descendente"])
            ascending = True if order == "Ascendente" else False

        df_resu = df_resu.sort_values(by=sort, ascending=ascending)

        total_pages = (len(df_resu) + 14) // 15

        page = st.number_input("Pagina: ", min_value=1, max_value=total_pages, step=1)
        index_start = (page - 1) * 15
        index_end = index_start + 15
        df_page = df_resu[primary_columns].iloc[index_start:index_end]

        st.divider()

        st.dataframe(
            df_page,
            height=(len(df_page) * 35) + 40,
            hide_index=True,
            column_config=utilstreamlit.TRANSLATIONS,
        )

        st.divider()
        btn1, btn2 = st.columns(2)
        with btn1:
            if st.button("Ver ficha de registros seleccionados"):
                st.session_state["filtered_df"] = df_resu
                st.switch_page("pages/07_data_sheet.py")
        with btn2:
            current_date = datetime.date.today().strftime("%Y-%m-%d")
            file_name = f"{dataset_name}_{current_date}.csv"
            csv_file = df_page.to_csv(index=False).encode("UTF-8")

            st.download_button(
                label="Descargar CSV de la página actual",
                data=csv_file,
                file_name=file_name,
                mime="text/csv",
            )

        st.divider()

        st.write("Seleccioná el ID de un registro para verlo detalladamente: ")
        id = st.selectbox("ID: ", df_page[columns_list[0]].tolist(), index=None)
        if id:
            record_full = df_resu[df_resu[columns_list[0]] == id]

            st.dataframe(record_full, use_container_width=True)

    else:
        st.info("No se encontraron registros")
