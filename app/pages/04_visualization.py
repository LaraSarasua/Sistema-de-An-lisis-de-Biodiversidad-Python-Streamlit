import streamlit as st
import pandas as pd
import sys
from pathlib import Path

base_path = Path(__file__).resolve().parent.parent
#st.text(base_path)
sys.path.append(str(base_path))
from utilstreamlit import generate_dataframe

from modules.visualization_mods import geography

st.title("Visualización")

dataset_name = st.session_state.get("current_dataset", "Iadiza") 
df = generate_dataframe(dataset_name)

st.subheader("Distribución de registros por localidad")

geography.geographic_stats(df)