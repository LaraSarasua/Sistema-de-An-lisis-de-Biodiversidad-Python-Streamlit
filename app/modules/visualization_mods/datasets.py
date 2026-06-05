from pathlib import Path
import streamlit as st
import pandas as pd
import validation
import utils


@st.cache_data
def get_comparative_data(base_path):
    """
    Generates a comparative summary of all processed datasets found in the
    processed_datasets directory.

    For each dataset, the function calculates:
    - Total number of records.
    - Percentage of records with valid coordinates.
    - Percentage of records with valid dates.
    - Overall data completeness percentage.

    The resulting metrics are returned as a DataFrame suitable for
    comparative analysis and visualization.

    Args:
        base_path (str | pathlib.Path): Base project directory containing
        the processed_datasets folder.

    Returns:
        pandas.DataFrame: DataFrame containing one row per dataset with the
        calculated comparison metrics. Returns an empty DataFrame if fewer
        than two CSV files are found.
    """
    processed_path = Path(base_path) / "processed_datasets"
    csv_files = list(processed_path.glob("*.csv"))
    if len(csv_files) < 2:
        return pd.DataFrame()

    results = []

    for file in csv_files:
        df = pd.read_csv(file)
        dataset = utils.clean_name(file)
        total = len(df)  # Cantidad de registros

        # Validaciones
        col_lat = (
            "decimalLatitude" if "decimalLatitude" in df.columns else "latitudeDecimal"
        )
        col_lon = (
            "decimalLongitude"
            if "decimalLongitude" in df.columns
            else "longitudeDecimal"
        )

        if col_lat in df.columns and col_lon in df.columns:
            coords_results = df.apply(
                validation.coords_validation, args=(col_lat, col_lon), axis=1
            )
            valid_coords = coords_results.sum()
            porc_coords = round((valid_coords / len(df)) * 100, 2)
        else:
            porc_coords = 0.0

        col_date = None
        if "eventDate" in df.columns:
            col_date = "eventDate"
        elif "modified" in df.columns:
            col_date = "modified"

        if col_date:
            date_results = df[col_date].apply(validation.is_valid_date)
            valid_dates = date_results.sum()
            porc_dates = round((valid_dates / total) * 100, 2)
        else:
            porc_dates = 0.0

        total_cells = df.count().sum()
        possible_cells = df.size
        porc_completitud = round((total_cells / possible_cells) * 100, 2)

        results.append(
            {
                "Dataset": dataset,
                "Total Registros": total,
                "Coordenadas Válidas (%)": porc_coords,
                "Fechas Válidas (%)": porc_dates,
                "Completitud Promedio (%)": porc_completitud,
            }
        )

    return pd.DataFrame(results)


def compare_datasets(base_path):
    """
    Displays a comparative table of processed datasets in the Streamlit
    interface.

    The table includes metrics such as total records, percentage of valid
    coordinates, percentage of valid dates, and overall completeness.
    Percentage-based metrics are displayed using progress bars.

    Args:
        base_path (str | pathlib.Path): Base project directory containing
        the processed_datasets folder.

    Returns:
        None
    """
    df_table = get_comparative_data(base_path)

    if df_table.empty:
        st.info("Se necesitan al menos 2 datasets procesados para ver la comparativa.")
        return

    st.dataframe(
        df_table,
        width="stretch",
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
            ),
        },
    )
