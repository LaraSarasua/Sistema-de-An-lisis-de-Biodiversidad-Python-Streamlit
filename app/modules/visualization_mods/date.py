import streamlit as st
import plotly.express as px
import pandas as pd


def records_per_year(df):
    """
    Displays a line chart showing the number of records per year based on
    the values in the "eventDate" column.

    Invalid, missing, or unparseable dates are excluded from the analysis.
    If any records are excluded, the function reports the number of omitted
    entries. The resulting chart is rendered in the Streamlit interface.

    Args:
        df (pandas.DataFrame): Dataset containing an "eventDate" column.

    Returns:
        None
    """
    if df is None:
        st.warning("El dataset seleccionado no se encuentra.")
        return
    
    if "eventDate" not in df.columns:
        st.warning("El dataset seleccionado no tiene la columna 'eventDate'.")
        return

    #si hay un error, "coerce" fuerza a pandas a meter NaT (not a time) en el df. UTC = True pasa todo a UTC
    date_converted = pd.to_datetime(df["eventDate"], errors="coerce", utc=True) 
    excluded_records = date_converted.isna().sum()
    valid_dates = date_converted.dropna()

    if valid_dates.empty:
        st.warning("No quedó ninguna fecha válida para graficar.")
        return
        
    df_years = valid_dates.dt.year.value_counts().reset_index()
    df_years.columns = ["Año", "Cantidad de Registros"]
    df_years = df_years.sort_values(by="Año")

    fig = px.line(
            df_years,
            x="Año",
            y="Cantidad de Registros",
            markers=True,
            color_discrete_sequence=["#64FCBD"],
    )
        
    fig.update_layout(
            width=800, height=600, margin=dict(t=50),
            template = "plotly"
        )

    beginning = df_years["Año"].min()
    end = df_years["Año"].max()
    fig.update_xaxes(
            range=[beginning, end],  
            dtick=5,                      
            tick0= beginning           
    )

    st.plotly_chart(fig, width="stretch")
        
    if excluded_records > 0:
        st.info(f"Se excluyeron **{excluded_records}** registros por tener fechas nulas o formato inconsistente.")
    
    