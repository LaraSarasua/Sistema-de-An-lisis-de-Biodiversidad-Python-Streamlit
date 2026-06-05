import streamlit as st
import csv
from pathlib import Path
import pandas as pd
import sys

ruta_base = Path(__file__).parent.parent
sys.path.append(str(ruta_base / "src"))
log_path = ruta_base / "logs" / "operations.log"

import utils

header = ["Fecha", "Dataset", "Operación", "Cantidad", "Estado"]

TRANSLATIONS = {
    "locality": "Localidad",
    "gbifID": "ID",
    "id": "ID",
    "scientificName": "Nombre Científico",
    "countryCode": "Código de País",
    "country": "País",
    "stateProvince": "Provincia",
    "modified": "Fecha de Modificación",
    "eventDate": "Fecha del Evento",
    "eventTime": "Hora del Evento",
    "recordedBy": "Observador",
    "decimalLatitude": "Latitud",
    "latitudeDecimal": "Latitud",
    "decimalLongitude": "Longitud",
    "longitudeDecimal": "Longitud",
    "kingdom": "Reino",
    "phylum": "Filo",
    "class": "Clase",
    "order": "Orden",
    "family": "Familia",
    "genus": "Género",
    "sex": "Sexo",
    "references": "Referencias",
    "license": "Licencia",
    "institutionCode": "Código de Institución",
    "collectionCode": "Código de Colección",
    "basisOfRecord": "Tipo de Registro",
    "occurrenceID": "ID de Ocurrencia",
    "catalogNumber": "Número de Catálogo",
    "taxonRank": "Rango Taxonómico",
    "identifiedBy": "Identificado por",
    "lifeStage": "Etapa de Vida",
    "dateIdentified": "Fecha de Identificación",
    "datasetName": "Nombre del Dataset",
    "informationWithheld": "Información Restringida",
    "verbatimLocality": "Localidad Original",
    "coordinateUncertaintyInMeters": "Incertidumbre de Coordenadas (m)",
    "taxonID": "ID Taxonómico",
    "rightsHolder": "Titular de Derechos",
    "specificEpithet": "Epíteto Específico",
    "vernacularName": "Nombre Común",
    "higherClassification": "Clasificación Superior",
    "geodeticDatum": "Dato Geodésico",
    "fieldNotes": "Notas de Campo",
    "behavior": "Comportamiento",
    "lifestage": "Etapa de Vida",
    "preparations": "Preparaciones",
}


def select_dataset_sidebar():
    """
    Creates a sidebar radio button to select the active dataset.

    The selected dataset is stored in Streamlit session state
    under the key "current_dataset".
    """

    names_datasets = ["Iadiza", "Inaturalist", "Xeno-canto"]

    if "current_dataset" not in st.session_state:
        st.session_state["current_dataset"] = names_datasets[0]

    if "dataset_radio" not in st.session_state:
        st.session_state["dataset_radio"] = st.session_state["current_dataset"]

    st.sidebar.radio("Seleccioná un dataset", names_datasets, key="dataset_radio")

    st.session_state["current_dataset"] = st.session_state["dataset_radio"]


def count_log(path):
    """
    Counts the number of records in a log file.

    Args:
        path (str | Path): Path to the log file.

    Returns:
        int: Total number of records found in the log file.
    """

    with open(path, "r", encoding="utf-8") as file:
        reader = csv.reader(file, delimiter="|")
        return sum(1 for _ in reader)


@st.cache_data
def generate_dataframe(name_dataset, use_raw=False):
    """
    Generates a pandas DataFrame from the selected dataset.

    Args:
        name_dataset (str): Dataset selected by the user.
        use_raw (bool): Whether to load the raw or processed dataset.

    Returns:
        DataFrame | None: Generated DataFrame if the dataset
        exists, otherwise None.
    """

    route, delim = utils.get_path_delim(name_dataset, use_raw=use_raw)

    ##en caso de no existir el procesado usa el dataset original

    if route == None:
        route, delim = utils.get_path_delim(name_dataset, use_raw=True)

    df = pd.read_csv(route, encoding="utf-8", delimiter=delim, low_memory=False)

    return df


def clean_and_count_countries(df):
    """
    Takes a DataFrame, removes phantom or unknown countries,
    and returns the clean DataFrame along with the number of valid countries.
    """
    df_clean = df.copy()
    garbage_values = ["Unknown", "ZZ", "", " "]

    columns_to_clean = ["country", "countryCode"]
    for col in columns_to_clean:
        if col in df_clean.columns:
            df_clean = df_clean[~df_clean[col].isin(garbage_values)]

    country_count = 0
    if "countryCode" in df_clean.columns:
        country_count = df_clean["countryCode"].nunique(dropna=True)
    elif "country" in df_clean.columns:
        country_count = df_clean["country"].nunique(dropna=True)

    return df_clean, country_count


list_taxonomic_keys = ["kingdom", "family", "scientificName"]
list_location_keys = ["locality", "stateProvince", "country", "countryCode"]


def get_popup_info(row):
    """
    Builds a text summary containing relevant observation information for
    display in a map popup.

    The generated text includes available taxonomic information, location
    details, and the observation date extracted from the provided record.

    Args:
        row (pandas.Series): Dataset row containing observation data.

    Returns:
        str: Formatted string with the information to be displayed in the
        popup.
    """
    info = "Información de la observación:\n"
    for key, data in row.items():
        if key in list_taxonomic_keys:
            info += f"{data} \n"
        if key in list_location_keys:
            info += f"{data} \n"
        if key in "modified":
            info += f"{data} \n"
    return info

def paginate_dataframe(df, page_size=15):
    """
    Splits a DataFrame into pages and returns the rows corresponding
    to the page selected by the user through a Streamlit widget.

    The function calculates the total number of pages, displays a page
    selector, and returns only the subset of rows belonging to the
    selected page.

    Args:
        df (pandas.DataFrame): DataFrame to be paginated.
        page_size (int, optional): Number of rows displayed per page.
            Defaults to 15.

    Returns:
        pandas.DataFrame: DataFrame slice containing only the rows of
        the selected page.
    """
    total_pages = max(1, (len(df) + page_size - 1) // page_size)

    page = st.number_input(
        "Página",
        min_value=1,
        max_value=total_pages,
        step=1,
    )

    start = (page - 1) * page_size
    end = start + page_size

    return df.iloc[start:end]
