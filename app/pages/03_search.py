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
import reading
st.set_page_config(layout="wide")
st.title("Página de Búsqueda")


dataset_name = st.session_state["current_dataset"]
df_full = utils.generate_dataframe(dataset_name, use_raw=True)
file_route,delimiter = utils.get_path_delim(dataset_name, use_raw=True)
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
col_province = "stateProvince" if "stateProvince" in columns_list else None #Xeno NO tiene campo "stateProvince"
col_date = "modified" if "modified" in columns_list else "eventDate" #Xeno tiene campo "eventDate"

#st.text(columns_list)
#st.text(col_scientific_name)


st.subheader("Búsqueda avanzada con filtros")
col3,col4,col5 = st.columns(3)
with col3:
    #Nombre científico (multiple, unicos y no nulos)
    scientific_name_list = df_full[col_scientific_name].dropna().unique().tolist()
    scientific_names = st.multiselect('Nombre científico: ',scientific_name_list)

    #Observador (busqueda libre)
with col4:
    recorded_by = st.text_input("Observador: ")

    #Pais (multiple, unicos y no nulos)
with col5:
    country_list = df_full[col_country].dropna().unique().tolist()
    if "Xeno-canto" == dataset_name:
        countries = st.multiselect("País: ",country_list)
    else:
        countries = st.multiselect("Código de país",country_list)

col6,col7 = st.columns(2)
    #Provincia (multiple, unicos y no nulos)
with col6:
    if col_province:
        state_province_list = df_full[col_province].dropna().unique().tolist()
        state_provinces = st.multiselect('Provincia: ',state_province_list)
    else:
        state_provinces = []
    #Rango de fechas (con valores en dataset)
with col7:
    #De String a DateObject
    df_full[col_date] = pd.to_datetime(df_full[col_date], errors="coerce")
    modified_list = df_full[col_date].dropna().unique()

    min_date = modified_list.min().date()
    max_date = modified_list.max().date()
    modified = st.date_input("Rango de fechas:",value=(min_date,max_date), min_value=min_date, max_value = max_date)


if st.button("Buscar y filtrar"):
    #funcion 5.A para busqueda libre
    filters_dict = {}
    if text:
        filters_dict[column] = text
    if recorded_by:
        filters_dict[col_recorded_by] = recorded_by
    
    records = modifications.search_records(df_full,filters_dict)
    df_resu = pd.DataFrame(records)

    #filtros
    if not df_resu.empty:
        if scientific_names:
            df_resu = df_resu[df_resu[col_scientific_name].isin(scientific_names)]
            
        if countries:
            df_resu = df_resu[df_resu[col_country].isin(countries)]
            
        if col_province and state_provinces:
            df_resu = df_resu[df_resu[col_province].isin(state_provinces)]

        if len(modified) == 2:
            first, last = modified
            #Convierto de vuelta
            df_resu[col_date] = pd.to_datetime(df_resu[col_date], errors="coerce")
            df_resu = df_resu.dropna(subset=[col_date])
            df_resu = df_resu[(df_resu[col_date].dt.date >= first) & (df_resu[col_date].dt.date <= last)]

    st.markdown(f"### Registros encontrados: `{len(df_resu)}`")
    if not df_resu.empty:
        #Elimino columnas completamente nulas
        full_null_columns_list = reading.ret_fully_null_columns(df_resu)
        df_resu = df_resu.drop(full_null_columns_list, axis=1)
        #Elimino columnas donde haya un único valor
        unique_columns_list = df_resu.columns[df_resu.nunique() == 1].tolist()
        df_resu = df_resu.drop(unique_columns_list, axis=1)

        st.dataframe(df_resu)
    else:
        st.info("No se encontraron registros")

    