import streamlit as st
import pandas as pd

st.set_page_config(layout='wide')
st.title("Página de Ficha de Datos")

if "filtered_df" in st.session_state and not st.session_state["filtered_df"].empty:
    df_resu = st.session_state["filtered_df"]
    st.dataframe(df_resu)



if st.button("Volver a la búsqueda"):
        st.switch_page("pages/03_search.py")