import streamlit as st
import pandas as pd
import plotly.express as px
import reading

def no_null_records(df):
    if df is None:
        st.warning("El dataset seleccionado no se encuentra.")
        return
    null_perc = reading.ret_missing_data_perc(df)
    clean_data = {
        col: 100.0 - float(perc.replace("%", "")) 
        for col, perc in null_perc.items()
    }
        
    df_fullness = (
        pd.DataFrame(list(clean_data.items()), columns=["Columna", "Completitud (%)"])
        .sort_values(by="Completitud (%)", ascending=True)
    )

    fig = px.bar(df_fullness,
            y="Columna",           
            x="Completitud (%)", 
            color_discrete_sequence=["#00C4B6"],
            orientation='h'
    )
        
    fig.update_layout(
            width=850, height=600, margin=dict(t=50),
            template="plotly"
    )
        
    st.plotly_chart(fig)
        