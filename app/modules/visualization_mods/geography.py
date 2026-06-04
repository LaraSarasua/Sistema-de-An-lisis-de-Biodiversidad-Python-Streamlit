import streamlit as st
import plotly.express as px
import utilstreamlit

def geographic_stats(df):
    """
    Displays geographic distribution statistics for a dataset.

    The function allows the user to select a geographic category (such as
    country, state/province, or locality) and visualizes the most frequent
    values in a bar chart. Available categories depend on the columns present
    in the dataset and the validity of the geographic information.

    Args:
        df (pandas.DataFrame): Dataset containing geographic information.

    Returns:
        None
    """
    if df is None:
        st.warning("El dataset seleccionado no se encuentra.")
        return
        
    df_clean, valid_countries_count = utilstreamlit.clean_and_count_countries(df)
            
    possible_columns = (
        ["country", "countryCode", "stateProvince", "locality"] 
        if valid_countries_count > 1 
        else ["stateProvince", "locality"]
    )
    
    available_columns = [col for col in possible_columns if col in df_clean.columns]

    if not available_columns:
        st.warning("No se encontraron columnas geográficas válidas.")
        return

    selected_column = st.selectbox(
        "Seleccione una categoría: ",
        available_columns,
        format_func=lambda col: utilstreamlit.TRANSLATIONS.get(col, col)
    )

    max_items = df_clean[selected_column].nunique(dropna=True)

    if max_items == 0:
        st.warning("La columna seleccionada no tiene datos válidos.")
        return

    default_value = min(10, max_items)
    translated_name = utilstreamlit.TRANSLATIONS.get(selected_column, selected_column)

    items_amount = st.slider(
        "Cantidad a mostrar: ", 
        min_value=1,
        max_value=max_items, 
        value=default_value
    )
    grouped = (
        df_clean[selected_column]
        .value_counts()
        .head(items_amount)
        .reset_index(name="count") 
    )

    fig = px.bar(
        grouped,
        x=selected_column,
        y="count",
        title=f"Top {items_amount} valores por {translated_name}",
        labels={
            selected_column: translated_name,
            "count": "Número de registros" 
        },
        color_discrete_sequence=["#00C4B6"],
    )

    fig.update_layout(
        height=600, margin=dict(t=50),
        template="plotly"
    )
    
    st.plotly_chart(fig, width='stretch')