import streamlit as st
from pathlib import Path
import pandas as pd
import utils

st.title("Exploración")

raw_paths = utils.get_all_raw_paths()


st.header("informacion general de los datasets")


df_iadiza = utils.generate_dataframe("Iadiza", use_raw=True)
df_inatualist = utils.generate_dataframe("Inaturalist", use_raw=True)
df_xeno = utils.generate_dataframe("Xeno-canto", use_raw=True)

## tabla correspondiente al punto A
st.table({
    "Iadiza": {
        "Nombre del archivo": raw_paths["Iadiza"].name,
        "Memoria utilizada": f"{df_iadiza.memory_usage(deep=True).sum() / (1024 ** 2):.2f} MB",
        "Última actualización": df_iadiza["lastInterpreted"].max().split("T")[0],
    },
    "Inaturalist": {
        "Nombre del archivo": raw_paths["Inaturalist"].name,
        "Memoria utilizada": f"{df_inatualist.memory_usage(deep=True).sum() / (1024 ** 2):.2f} MB",
        "Última actualización": df_inatualist["modified"].max().split("T")[0],
    },
    "Xeno-canto": {
        "Nombre del archivo": raw_paths["Xeno-canto"].name,
        "Memoria utilizada": f"{df_xeno.memory_usage(deep=True).sum() / (1024 ** 2):.2f} MB",
        "Última actualización": df_xeno["eventDate"].max(),
        
    },
})


