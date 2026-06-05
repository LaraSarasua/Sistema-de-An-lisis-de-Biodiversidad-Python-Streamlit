import streamlit as st
import pandas as pd
import altair as alt
import reading


def no_null_records(df):
    """
    Displays the completeness percentage of each dataset attribute in a
    horizontal bar chart.

    The completeness percentage is calculated as the proportion of non-null
    values for each column. Results are visualized using an Altair chart,
    allowing quick identification of attributes with missing data.

    Args:
        df (pandas.DataFrame): Dataset to analyze.

    Returns:
        None
    """
    if df is None:
        st.warning("El dataset seleccionado no se encuentra.")
        return

    null_perc = reading.ret_missing_data_perc(df)
    clean_data = {
        col: 100.0 - float(perc.replace("%", "")) for col, perc in null_perc.items()
    }

    df_fullness = pd.DataFrame(
        list(clean_data.items()), columns=["Atributos", "Completitud (%)"]
    )

    bars = (
        alt.Chart(df_fullness)
        .mark_bar(cornerRadiusEnd=3.3)
        .encode(
            x=alt.X(
                "Completitud (%):Q",
                title="Completitud (%)",
                scale=alt.Scale(domain=[0, 100]),
            ),
            y=alt.Y("Atributos:N", sort="-x", title=None),
            color=alt.Color(
                "Completitud (%):Q", scale=alt.Scale(scheme="teals"), legend=None
            ),
        )
    )

    text = bars.mark_text(align="right", baseline="middle", dx=-5).encode(
        text=alt.Text("Completitud (%):Q", format=".1f"),
        color=alt.condition(
            alt.datum["Completitud (%)"] > 15, alt.value("white"), alt.value("black")
        ),
    )

    chart = (
        (bars + text)
        .properties(height=alt.Step(20))
        .configure_axis(labelFontSize=12, titleFontSize=14)
    )

    st.altair_chart(chart, width="stretch")
