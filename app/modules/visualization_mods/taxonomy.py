import streamlit as st
import pandas as pd
import plotly.express as px
import utilstreamlit
def taxonomy_distribution (df):
    if df is not None:
        columns = ['class', 'order', 'family']
        available_columns = [col for col in columns if col in df.columns]
        
        if len(available_columns) == 0:
            st.warning("El dataset actual no tiene las categorías necesarias.")
        else:
            selected_column = st.selectbox(
                "Seleccione una categoría: ",
                available_columns,
                format_func=lambda col: utilstreamlit.TRANSLATIONS.get(col, col)
            )
        
            translated_name = utilstreamlit.TRANSLATIONS.get(selected_column, selected_column)
            grouped = (
                        df[selected_column]
                        .value_counts()
                        .reset_index(name="count") 
                    )
                        
            total = grouped["count"].sum()
            grouped["label"] = grouped[selected_column] + " - " + (grouped["count"] / total * 100).round(1).astype(str) + "%"
            
            fig = px.pie(grouped, 
                        values=grouped['count'],
                        names="label", 
                        title=f'Distribución de registros por {translated_name}',
                        color_discrete_sequence=px.colors.sequential.Tealgrn  
                        )
            fig.update_traces(textinfo='percent', textposition='inside')
            fig.update_layout(
                    width=800, height=600, margin=dict(t=50),
                    template = "plotly"
                    )
            st.plotly_chart(fig)
    else:
        st.warning("El dataset seleccionado no se encuentra.")