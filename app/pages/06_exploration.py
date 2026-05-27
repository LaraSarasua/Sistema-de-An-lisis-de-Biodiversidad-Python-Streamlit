import streamlit as st
from pathlib import Path
import pandas as pd
import utils

st.title("Exploración")

raw_paths = utils.get_all_raw_paths()

st.set_page_config(layout="wide")

st.header("informacion general de los datasets")


df_iadiza = utils.generate_dataframe("Iadiza", use_raw=True)
df_inatualist = utils.generate_dataframe("Inaturalist", use_raw=True)
df_xeno = utils.generate_dataframe("Xeno-canto", use_raw=True)

## tabla correspondiente al punto A

#función que devuelve la cantidad de memoria por dataframe en mb
def mb (df):
    return f"{df.memory_usage(deep=True).sum() / (1024 ** 2):.2f} MB"



st.table({
    "Iadiza": {
        "Nombre del archivo": raw_paths["Iadiza"].name,
        "Memoria utilizada": mb(df_iadiza),
        "Última actualización": df_iadiza["lastInterpreted"].max().split("T")[0],
    },
    "Inaturalist": {
        "Nombre del archivo": raw_paths["Inaturalist"].name,
        "Memoria utilizada": mb(df_inatualist),
        "Última actualización": df_inatualist["modified"].max().split("T")[0],
    },
    "Xeno-canto": {
        "Nombre del archivo": raw_paths["Xeno-canto"].name,
        "Memoria utilizada": mb(df_xeno),
        "Última actualización": df_xeno["eventDate"].max(),
    }
    }

)

st.divider()
##selector de informacion detallada correspondiente al punto b
st.header("Selecciona un dataset para ver su información detallada")
opcion = st.selectbox("",[ "Iadiza", "Inaturalist", "Xeno-canto"])

def detailed_info(df):


    col1, col2, col3 = st.columns(3)

    with col1:
        st.subheader("Cantidad de registros")
        st.text(len(df))

    with col2:
        st.subheader("Columnas del dataset")
        st.write(df.columns.tolist())
    
    with col3:
        st.subheader("Porcentaje de valores nulos por columna")
        st.write(((df.isnull().sum() * 100) / len(df)).round(2).to_list())

if opcion == "Iadiza":
    st.subheader("Información detallada del dataset Iadiza:")
    detailed_info(df_iadiza)
    st.write(df_iadiza.info())
elif opcion == "Inaturalist":
    st.subheader("Información detallada del dataset Inaturalist:")
    detailed_info(df_inatualist)
elif opcion == "Xeno-canto":
    st.subheader("Información detallada del dataset Xeno-canto:")
    detailed_info(df_xeno)


