import sys
from pathlib import Path
module_path = (Path(__file__).resolve().parent.parent.parent / "src")

processed_path = module_path/"processed_datasets"

if str(module_path) not in sys.path:
    sys.path.append(str(module_path))

import streamlit as st
import insertion 
from utilstreamlit import generate_dataframe
from utils import get_path_delim

dataset_fields = {
    "Iadiza" : insertion.list_iadiza,
    "Inaturalist" : insertion.list_inaturalist,
    "Xeno-canto" : insertion.list_xeno
}

st.title("Gestión")

st.subheader("¿Qué operación deseas realizar?")

dataset_name = st.session_state["current_dataset"]

path, delim = get_path_delim(dataset_name)

st.session_state.setdefault("mostrar_formulario", False)


if st.button("Insertar"):
    st.session_state.mostrar_formulario = True


if st.session_state.mostrar_formulario:

    list = dataset_fields.get(dataset_name, [])
    
    with st.form("formulario"):
        st.write("Por favor, completa los siguientes campos para insertar un nuevo registro:")
        
        record = insertion.generate_empty_record(list)
        
        for field in list:
            record[field] = st.text_input(field)

        submit = st.form_submit_button("Enviar")


    if submit:

        valid = insertion.validate_record(record)

        if valid: 
            insertion.insert_record(
                path,
                path,
                delim,
            )

            st.success(
                "Registro insertado correctamente."
            )

            st.session_state.mostrar_formulario = False

        else:
            st.error(
                "Error. El registro contiene datos invalidos."
            )
