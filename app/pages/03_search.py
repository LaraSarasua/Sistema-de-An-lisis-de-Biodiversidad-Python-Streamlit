import streamlit as st
from pathlib import Path
import pandas as pd

import sys

module_path = (Path(__file__).resolve().parent.parent.parent / "src")

if str(module_path) not in sys.path:
    sys.path.append(str(module_path))

#st.text(module_path)
import modifications
import utils
 
st.title("Página de Búsqueda")


dataset_name,file_route,delimiter,encoding = utils.choose_dataset()

#st.text(file_route)
#st.text(delimiter)

df_full = pd.read_csv(file_route, delimiter=delimiter, encoding=encoding,low_memory=False)
columns_list = df_full.columns.to_list()

#EJERCICIO 2.A
st.subheader("Búsqueda por texto libre")
col1,col2 = st.columns(2)
with col1:
    column = st.selectbox("Elige la columna: ", columns_list)
with col2:
    text = st.text_input("Ingrese el texto a buscar:")

#EJERCICIO 2.B

#Valido antes (depende el dataset)
col_scientific_name = "scientificName" if "scientificName" in columns_list else None
col_recorded_by = "recordedBy" if "recordedBy" in columns_list else None
col_country = "countryCode" if "countryCode" in columns_list else "country" #Xeno tiene campo "country"
col_province = "stateProvince" if "stateProvince" in columns_list else None
col_date = "modified" if "modified" in columns_list else "eventDate" #Xeno tiene campo "eventDate"






st.subheader("Búsqueda avanzada con filtros")
col3,col4 = st.columns(2)
with col3:
    #Nombre científico (multiple, unicos y no nulos)
    scientific_name_list = df_full[col_scientific_name].dropna().unique().tolist()
    scientific_name = st.selectbox('Nombre científico: ',scientific_name_list)

    #Observador (busqueda libre)
    recorded_by = st.text_input("Observador")

    #Pais (multiple, unicos y no nulos)


dict = {column : text}

records = modifications.search_records(file_route,delimiter,encoding,dict)
df_result = pd.DataFrame(records)

st.write('Registros encontrados: ')
st.dataframe(df_result, use_container_width=True)