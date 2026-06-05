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
    """
    if "search_resu" in st.session_state:
        del st.session_state["search_resu"]

    text_keys = ["text_input", "recorded_by_input", "column_input"]
    for key in text_keys:
        if key in st.session_state:
            st.session_state[key] = ""

    list_keys = ["province_input", "country_input", "sc_names_input"]
    for key in list_keys:
        if key in st.session_state:
            st.session_state[key] = []

    if "exclude_date_input" in st.session_state:
        st.session_state["exclude_date_input"] = False

    st.session_state["reset_counter"] += 1

def get_dataset_columns(columns_list):
    """
    Returns a mapping of logical field names to the corresponding dataset
    column names based on the available columns.

    This function normalizes differences between supported datasets by
    identifying the appropriate column names for commonly used fields such
    as scientific name, observer, country, province, and date.

    Args:
        columns_list (list[str]): List of column names available in the dataset.

    Returns:
        dict: Dictionary containing the resolved column names with the
            following keys:
            - "scientific_name" (str | None): Scientific name column.
            - "recorded_by" (str | None): Observer/recorder column.
            - "country" (str): Country or country code column.
            - "province" (str | None): Province/state column.
            - "date" (str): Date column.
    """
    return {
        "scientific_name":
            "scientificName" if "scientificName" in columns_list else None,

        "recorded_by":
            "recordedBy" if "recordedBy" in columns_list else None,

        "country":
            "countryCode" if "countryCode" in columns_list else "country",

        "province":
            "stateProvince" if "stateProvince" in columns_list else None,

        "date":
            "modified" if "modified" in columns_list else "eventDate",
    }

def apply_filters(
    df,
    scientific_names,
    countries,
    state_provinces,
    date_range,
    exclude_none_date,
    col_scientific_name,
    col_country,
    col_province,
    col_date,
):
    """
    Apply advanced search filters to a dataframe.

    Args:
        df (pd.DataFrame): DataFrame to filter.
        scientific_names (list): Selected scientific names.
        countries (list): Selected countries.
        state_provinces (list): Selected provinces.
        date_range (tuple | list): Selected date range.
        exclude_none_date (bool): Whether to exclude records with null dates.
        col_scientific_name (str): Scientific name column.
        col_country (str): Country column.
        col_province (str | None): Province column.
        col_date (str): Date column.

    Returns:
        pd.DataFrame: Filtered dataframe.
    """
    if scientific_names:
        df = df[df[col_scientific_name].isin(scientific_names)]

    if countries:
        df = df[df[col_country].isin(countries)]

    if col_province and state_provinces:
        df = df[df[col_province].isin(state_provinces)]

    if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
        first, last = date_range
        first_ts = pd.to_datetime(first, utc=True)
        last_ts = pd.to_datetime(last, utc=True) + pd.Timedelta(
            hours=23, minutes=59, seconds=59
        )

        df[col_date] = pd.to_datetime(
            df[col_date], errors="coerce", utc=True
        )

        if exclude_none_date:
            df = df[
                (df[col_date] >= first_ts) & (df[col_date] <= last_ts)
            ]
        else:
            df = df[
                (
                    (df[col_date] >= first_ts)
                    & (df[col_date] <= last_ts)
                )
                | df[col_date].isna()
            ]
    return df

def count_unique_values(df, column_name):
    """
    Counts the number of unique, non-empty values in a specified DataFrame column.

    This function checks if the column exists in the DataFrame, removes actual
    null values (like NaN or None), and filters out strings that are empty 
    or contain only whitespace.

    Args:
        df (pandas.DataFrame): The DataFrame containing the data.
        column_name (str): The name of the column to analyze.

    Returns:
        int: The count of unique, valid values. Returns 0 if the column
             does not exist or is empty.
    """
    if column_name and column_name in df.columns:
        valid_unique_values = [
            x for x in df[column_name].dropna().unique() 
            if str(x).strip() != ""
        ]
        return len(valid_unique_values)
    
    return 0
    
st.set_page_config(layout="wide")
st.title("Página de Búsqueda")

if "reset_counter" not in st.session_state:
    st.session_state["reset_counter"] = 0

dataset_name = st.session_state["current_dataset"]

if "previous_dataset" not in st.session_state:
    st.session_state["previous_dataset"] = dataset_name


if st.session_state["previous_dataset"] != dataset_name:
    clean_inputs_dataframe()

    st.session_state["previous_dataset"] = dataset_name


df_full = utilstreamlit.generate_dataframe(dataset_name)
columns_list = df_full.columns.to_list()

with st.expander("Búsqueda por texto libre", expanded=False):
    # EJERCICIO 2.A
    col1, col2 = st.columns(2)
    with col1:
        column = st.selectbox("Elige la columna: ", columns_list, key="column_input")
    with col2:
        text = st.text_input("Ingrese el texto a buscar:", key="text_input")

# EJERCICIO 2.B


# Valido antes (depende el dataset)
cols = get_dataset_columns(columns_list)

col_scientific_name = cols["scientific_name"]
col_recorded_by = cols["recorded_by"]
col_country = cols["country"]
col_province = cols["province"]
col_date = cols["date"]

if "search_resu" in st.session_state and not st.session_state["search_resu"].empty:
    df_options = st.session_state["search_resu"]
else:
    df_options = df_full

with st.expander("Búsqueda avanzada con filtros", expanded=False):
    col3, col4, col5 = st.columns(3)
    with col3:
        # Nombre científico (multiple, unicos y no nulos)
        scientific_name_list = [
            x for x in df_options[col_scientific_name].dropna().unique() 
            if str(x).strip() != ""
        ]
        scientific_names = st.multiselect(
            "Nombre científico: ", scientific_name_list, key="sc_names_input"
        )

        # Observador (busqueda libre)
    with col4:
        recorded_by = st.text_input("Observador: ", key="recorded_by_input")

        # Pais (multiple, unicos y no nulos)
    with col5:
        country_list = [
            x for x in df_options[col_country].dropna().unique() 
            if str(x).strip() != ""
        ]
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
            state_province_list = [
            x for x in df_options[col_province].dropna().unique() 
            if str(x).strip() != ""
            ]
            state_provinces = st.multiselect(
                "Provincia: ", state_province_list, key="province_input"
            )
        else:
            state_provinces = []
        # Rango de fechas (con valores en dataset)
    with col7:
        # De String a DateObject
        df_full[col_date] = pd.to_datetime(
            df_full[col_date], errors="coerce", utc=True
        )
        modified_list = df_full[col_date].dropna().unique()
        dynamic_date_key = f"date_range_input_{st.session_state['reset_counter']}"
        if len(modified_list) > 0:
            min_date = modified_list.min().date()
            max_date = modified_list.max().date()
            modified = st.date_input(
                "Rango de fechas:",
                value=(min_date, max_date),
                min_value=min_date,
                max_value=max_date,
                key=dynamic_date_key
            )
        else:
            modified = st.date_input(
                "Rango de fechas:",
                value=[],
                key=dynamic_date_key
            )
        exclude_none_date = st.checkbox("Excluir registros sin fecha", key="exclude_date_input")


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
            df_resu = apply_filters(
                df=df_resu,
                scientific_names=scientific_names,
                countries=countries,
                state_provinces=state_provinces,
                date_range=modified,
                exclude_none_date=exclude_none_date,
                col_scientific_name=col_scientific_name,
                col_country=col_country,
                col_province=col_province,
                col_date=col_date,
            )
        st.session_state["search_resu"] = df_resu

        st.rerun()


with btn4:
    st.button("Limpiar filtros", on_click=clean_inputs_dataframe)


st.divider()

if "search_resu" in st.session_state:
    df_resu = st.session_state["search_resu"]
    st.markdown(f"### Registros encontrados: `{len(df_resu)}`")
    with st.expander("Estadísticas", expanded=False):
        st.subheader("Estadísticas de la búsqueda")

        unique_species_count = count_unique_values(df_resu, col_scientific_name)
        unique_countries_count = count_unique_values(df_resu, col_country)
        unique_provinces_count = count_unique_values(df_resu, col_province)
        unique_observers_count = count_unique_values(df_resu, col_recorded_by)

        met1, met2, met3, met4 = st.columns(4)
        with met1:
            st.metric(label="Cantidad de especies únicas:", value=unique_species_count)
        with met2:
            st.metric(label="Países representados:", value=unique_countries_count)
        with met3:
            st.metric(label="Provincias representadas:", value=unique_provinces_count)
        with met4:
            st.metric(label="Observadores:", value=unique_observers_count)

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

        df_page = utilstreamlit.paginate_dataframe(df_resu)

        st.divider()

        st.dataframe(
            df_page[primary_columns],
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
