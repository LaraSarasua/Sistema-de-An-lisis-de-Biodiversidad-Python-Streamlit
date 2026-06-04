import streamlit as st
import plotly.express as px
import utilstreamlit

def taxonomy_distribution (df):
    """
    Displays the distribution of records across taxonomic categories using
    an interactive pie chart.

    The user can select among the available taxonomic levels (class, order,
    or family). The function groups records by the selected category and
    visualizes their relative proportions in the dataset.

    Args:
        df (pandas.DataFrame): Dataset containing taxonomic information.

    Returns:
        None
    """
    if df is None:
        st.warning("El dataset seleccionado no se encuentra.")
        return
    
    columns = ['class', 'order', 'family']
    available_columns = [col for col in columns if col in df.columns]
        
    if len(available_columns) == 0:
        st.warning("El dataset actual no tiene las categorías necesarias.")
        return
    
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
    fig.update_layout(width=800, 
                      height=600, 
                      margin=dict(t=50),
                      template = "plotly"
                    )
    st.plotly_chart(fig)
