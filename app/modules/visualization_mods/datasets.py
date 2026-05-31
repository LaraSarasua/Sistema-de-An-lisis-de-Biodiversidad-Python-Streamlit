from pathlib import Path
import streamlit as st
import pandas as pd
import validation
import utils

@st.cache_data
def get_comparative_data(base_path):
    processed_path = Path(base_path) / "processed_datasets"
    csv_files = list(processed_path.glob("*.csv"))
    if len(csv_files) < 2:
        return pd.DataFrame()
    
    results = []
    
    for file in csv_files:
        df = pd.read_csv(file)
        dataset = utils.clean_name(file) 
        total = len(df) # Cantidad de registros

        # Validaciones
        col_lat = "decimalLatitude" if "decimalLatitude" in df.columns else "latitudeDecimal"
        col_lon = "decimalLongitude" if "decimalLongitude" in df.columns else "longitudeDecimal"

        if col_lat in df.columns and col_lon in df.columns:
            coords_results = df.apply(validation.coords_validation, args=(col_lat, col_lon), axis=1)
            valid_coords = coords_results.sum()
            porc_coords = round((valid_coords / len(df)) * 100, 2)
        else:
            porc_coords = 0.0

        if "eventDate" in df.columns:
            resultados_fechas = df["eventDate"].apply(validation.check_invalid_date)
            fechas_validas = resultados_fechas.sum()
            porc_fechas = round((fechas_validas / total) * 100, 2)
        else:
            porc_fechas = 0.0

        total_cells = df.count().sum()
        possible_cells = df.size 
        porc_completitud = round((total_cells / possible_cells) * 100, 2)
        
        results.append({
            "Dataset": dataset,
            "Total Registros": total,
            "Coordenadas Válidas (%)": porc_coords,
            "Fechas Válidas (%)": porc_fechas,
            "Completitud Promedio (%)": porc_completitud
        })

    return pd.DataFrame(results)

def compare_datasets(base_path):
    df_table = get_comparative_data(base_path)
    
    if df_table.empty:
        st.info("Se necesitan al menos 2 datasets procesados para ver la comparativa.")
        return
        
    st.dataframe(
        df_table,
        width='stretch',
        hide_index=True,
        column_config={
            "Coordenadas Válidas (%)": st.column_config.ProgressColumn(
                "Coordenadas Válidas", 
                format="%.2f %%",     
                min_value=0,
                max_value=100,
            ),
            "Fechas Válidas (%)": st.column_config.ProgressColumn(
                "Fechas Válidas",
                format="%.2f %%",
                min_value=0,
                max_value=100,
            ),
            "Completitud Promedio (%)": st.column_config.ProgressColumn(
                "Completitud Promedio",
                format="%.2f %%",
                min_value=0,
                max_value=100,
            )
        }
    )