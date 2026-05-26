import csv
import utils 
import streamlit as st
from pathlib import Path

"scientificName","kingdom", "family","genus"

list_iadiza=[ "scientificName","kingdom", "family","genus","eventDate","eventTime","verbatimEventDate","dateIdentified","license", "modified", "institutionCode", "collectionCode", "basisOfRecord", "occurrenceID", "catalogNumber", "recordedBy", "occurrenceStatus", "continent", "country", "countryCode", "stateProvince", "locality", 

"phylum", "class", "order", "genericName", "specificEpithet", "taxonRank", "taxonomicStatus", "datasetKey", "lastInterpreted", "issue", "hascordinate", "hasgeospatiallssues", "taxonkey", "acceptedTaxonKey", "kingdomKey", "phylumKey",

"classKey", "orderKey", "familyKey", "genusKey", "speciesKey", "species", "acceptedScientificName", "verbatimScientificName", "protocol", "lastParsed", "lastCrawled", "repatriated", "isSequenced", "gbifRegion", "publishedByGbifRegion", "iucnRedListCategory"]

list_inaturalist=["scientificName", "kingdom", "family","genus","eventDate","eventTime","verbatimEventDate","dateIdentified","modified","ocurrenceID", "basisOfRecord",  "institutionCode", "collectionCode", "datasetName", "informationWithheld", "catalogNumber", "references", "recordedBy", "identifiedBy", "captive", "verbatimLocality",

"decimalLatitude", "decimalLongitude", "coordinateUncertaintyInMeters", "geodeticDatum", "countryCode", "stateProvince", "identificationID", "dateIdentified", "taxonID",  "taxonRank", "phylum", "class", "order",

 "genus", "license", "rightsHolder", "publishingCountry", "sex", "lifeStage", "reproductiveCondition", "vitality", "dynamicProperties"]

list_xeno=["scientificName","kingdom", "family","genus","eventDate","eventTime","verbatimEventDate","dateIdentified","modified","catalogNumber", "basisOfRecord", "collectionCode", "dynamicProperties", "specificEpithet", "taxonRank", "higherClassification", "nomenclaturalCode", "vernacularName",

"longitudeDecimal", "latitudeDecimal", "geodeticDatum", "country", "locality", "verbatimElevation", "recordedBy", "fieldNotes", "behavior", "sex", "lifestage",

"preparations", "references", "Associated Taxa", "rightsHolder", "license"]


st.title("Gestión")

## Paths
import sys

module_path = (Path(__file__).resolve().parent.parent.parent / "src")

processed_path = module_path/"processed_datasets"

if str(module_path) not in sys.path:
    sys.path.append(str(module_path))

import insertion
import modifications
import utils
import deletion

dataset_name = st.session_state["current_dataset"]

dataset_path,delimiter = utils.get_path_delim(dataset_name, use_raw=True)



st.subheader("¿Qué operación deseas realizar?")


if "mostrar_formulario" not in st.session_state:
    st.session_state.mostrar_formulario = False


if st.button("Insertar"):
    st.session_state.mostrar_formulario = True


if st.session_state.mostrar_formulario:
    st.write("Insertar registro")
    
    with st.form("formulario"):
        st.write("Por favor, completa los siguientes campos para insertar un nuevo registro:")
               
        # Selección de la lista según el dataset
        if dataset_name == "Inaturalist":
            lista_actual = list_inaturalist
        elif dataset_name == "Iadiza":
            lista_actual = list_iadiza
        elif dataset_name == "Xeno-canto":            
            lista_actual = list_xeno

 
        record = insertion.generate_empty_record(lista_actual)
        for key in lista_actual:

            elem = st.text_input(key, key=f"input_{key}")
            record[key] = elem

        submit = st.form_submit_button("Enviar")


    if submit:
        st.write("Procesando el registro...")
        
        esvalido = insertion.validate_record(record)

        if esvalido:
            insertion.insert_record(dataset_path, processed_path, delimiter)
            st.success("Registro insertado correctamente.")
            st.session_state.mostrar_formulario = False 
        else:
            st.error("Error: El registro no es válido. Por favor, verifica los datos ingresados.")


##if st.button("Modificar"):
  #  modifications.modify_record(dataset_path, processed_path)
#if st.button("Eliminar"):
 #   deletion.delete_record(dataset_path, processed_path)

