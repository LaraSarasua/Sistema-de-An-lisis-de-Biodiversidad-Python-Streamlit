import streamlit as st


def select_dataset_sidebar():
    """
    Creates a sidebar selector for choosing the active dataset.

    The selected dataset is stored in Streamlit session_state
    using the key "current_dataset", allowing the selection
    to persist between pages during the session.
    """

    names_datasets = ["Iadiza", "Inaturalist", "Xeno-canto"]

    if "current_dataset" not in st.session_state:
      st.session_state["current_dataset"] = names_datasets[0]
    
    dataset_selected = st.sidebar.radio(
        "Seleccioná un dataset",
        names_datasets,
        )

    st.session_state["current_dataset"] = dataset_selected