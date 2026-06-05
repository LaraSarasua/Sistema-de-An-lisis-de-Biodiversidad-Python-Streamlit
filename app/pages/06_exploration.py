import streamlit as st
from pathlib import Path
import pandas as pd
import utils
import validation
import utilstreamlit

st.set_page_config(layout="wide")

st.title("Exploración")

raw_paths = utils.get_all_raw_paths()


st.header("informacion general de los datasets")


df_iadiza = pd.read_csv(
    raw_paths["Iadiza"], encoding="utf-8", delimiter="\t", low_memory=False
)
df_inaturalist = pd.read_csv(
    raw_paths["Inaturalist"], encoding="utf-8", delimiter=",", low_memory=False
)
df_xeno = pd.read_csv(
    raw_paths["Xeno-canto"], encoding="utf-8", delimiter=",", low_memory=False
)

## tabla correspondiente al punto A


# función que devuelve la cantidad de memoria por dataframe en mb
def memory_usage_in_mb(df):
    """
    Calculates the memory usage of a DataFrame and returns it as a formatted
    string in megabytes (MB).

    Args:
        df (pandas.DataFrame): DataFrame whose memory usage will be calculated.

    Returns:
        str: Memory usage of the DataFrame formatted in megabytes with
        two decimal places (e.g., "12.34 MB").
    """
    return f"{df.memory_usage(deep=True).sum() / (1024 ** 2):.2f} MB"


st.table(
    {
        "Iadiza": {
            "Nombre del archivo": raw_paths["Iadiza"].name,
            "Memoria utilizada": memory_usage_in_mb(df_iadiza),
            "Última actualización": df_iadiza["lastInterpreted"].max().split("T")[0],
        },
        "Inaturalist": {
            "Nombre del archivo": raw_paths["Inaturalist"].name,
            "Memoria utilizada": memory_usage_in_mb(df_inaturalist),
            "Última actualización": df_inaturalist["modified"].max().split("T")[0],
        },
        "Xeno-canto": {
            "Nombre del archivo": raw_paths["Xeno-canto"].name,
            "Memoria utilizada": memory_usage_in_mb(df_xeno),
            "Última actualización": df_xeno["eventDate"].max(),
        },
    }
)

st.divider()
##selector de informacion detallada correspondiente al punto b
st.header("Selecciona un dataset para ver su información detallada")
opcion = st.selectbox("", ["Iadiza", "Inaturalist", "Xeno-canto"])


def detailed_info(df):
    """
    Displays detailed information about a dataset in a Streamlit interface.

    The function shows:
    - The total number of records.
    - The list of dataset columns.
    - The percentage of missing values for each column.

    Information is organized into three Streamlit columns.

    Args:
        df (pandas.DataFrame): Dataset to analyze and display.

    Returns:
        None
    """
    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("Cantidad de registros")
        st.subheader(len(df))

    with col2:
        st.subheader("Columnas del dataset")
        st.write(df.columns.tolist())

    with col3:
        st.subheader("Porcentaje de valores nulos por columna")
        st.write(((df.isnull().sum() * 100) / len(df)).round(2).to_list())


if opcion == "Iadiza":
    st.subheader("Información detallada del dataset Iadiza:")
    detailed_info(df_iadiza)
elif opcion == "Inaturalist":
    st.subheader("Información detallada del dataset Inaturalist:")
    detailed_info(df_inaturalist)
elif opcion == "Xeno-canto":
    st.subheader("Información detallada del dataset Xeno-canto:")
    detailed_info(df_xeno)

st.divider()
##tabla comparativa correspondiente al punto c
st.subheader("Tabla comparativa de los datasets")


def comparative_info(df):
    """
    Calculates comparative quality metrics for a dataset.

    The function computes:
    - Percentage of records with valid geographic coordinates.
    - Percentage of records with valid dates.
    - Percentage of complete cells in the dataset.

    Args:
        df (pandas.DataFrame): Dataset to analyze.

    Returns:
        tuple[float, float, float]:
            - prcv: Percentage of records with valid coordinates.
              Returns 0 if coordinate columns are not present.
            - prfv: Percentage of records with valid dates.
            - pccp: Percentage of complete cells in the dataset.
    """
    columns = df.columns.tolist()

    try:
        prcv = df["decimalLatitude"].notnull() & df["decimalLongitude"].notnull()
    except KeyError:
        try:
            prcv = df["latitudeDecimal"].notnull() & df["longitudeDecimal"].notnull()
        except KeyError:
            prcv = 0

    if prcv is not 0:
        prcv = round(((prcv.sum() * 100) / len(df)), 2)

    if "modified" in columns:
        prfv = df["modified"].apply(lambda x: validation.is_valid_date(x))
    elif "eventDate" in columns:
        prfv = df["eventDate"].apply(lambda x: validation.is_valid_date(x))

    prfv = (prfv.sum() * 100) / len(df)

    total_cells = df.count().sum()
    possible_cells = df.size

    pccp = round((total_cells / possible_cells) * 100, 2)

    return prcv, prfv, pccp


prcv_iadiza, prfv_iadiza, pccp_iadiza = comparative_info(df_iadiza)
prcv_inaturalist, prfv_inaturalist, pccp_inaturalist = comparative_info(df_inaturalist)
prcv_xeno, prfv_xeno, pccp_xeno = comparative_info(df_xeno)


st.table(
    {
        "Iadiza": {
            "Cantidad de registros": len(df_iadiza),
            "Porcentaje de registros con coordenadas validas": f"{round(prcv_iadiza, 2)}%",
            "Porcentaje de registros con fechas validas": f"{round(prfv_iadiza, 2)}%",
            "Porcentaje de campos completados en promedio": f"{round(pccp_iadiza, 2)}%",
        },
        "Inaturalist": {
            "Cantidad de registros": len(df_inaturalist),
            "Porcentaje de registros con coordenadas validas": f"{round(prcv_inaturalist, 2)}%",
            "Porcentaje de registros con fechas validas": f"{round(prfv_inaturalist, 2)}%",
            "Porcentaje de campos completados en promedio": f"{round(pccp_inaturalist, 2)}%",
        },
        "Xeno-canto": {
            "Cantidad de registros": len(df_xeno),
            "Porcentaje de registros con coordenadas validas": f"{round(prcv_xeno, 2)}%",
            "Porcentaje de registros con fechas validas": f"{round(prfv_xeno, 2)}%",
            "Porcentaje de campos completados en promedio": f"{round(pccp_xeno, 2)}%",
        },
    }
)


st.divider()

##selector correspondiente al punto d

st.selectbox(
    "Selecciona un dataset para ver su documento markdown",
    ["Seleccione porfavor", "Iadiza", "Inaturalist", "Xeno-canto"],
    key="selector",
)

md_files = {
    "Iadiza": Path(__file__).parent.parent.parent
    / "documentation"
    / "dataset_iadiza.md",
    "Inaturalist": Path(__file__).parent.parent.parent
    / "documentation"
    / "dataset_inaturalist.md",
    "Xeno-canto": Path(__file__).parent.parent.parent
    / "documentation"
    / "dataset_xeno-canto.md",
}

if st.session_state.selector in md_files:
    md_path = md_files[st.session_state.selector]
    with open(md_path, "r", encoding="utf-8") as file:
        md_content = file.read()
        st.markdown(md_content)
