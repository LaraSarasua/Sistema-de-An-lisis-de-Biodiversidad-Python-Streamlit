import streamlit as st
from pathlib import Path

import sys

module_path = (Path("..") / "src").resolve()  #YO EJECUTO DESDE CARPETA APP

if str(module_path) not in sys.path:
    sys.path.append(str(module_path))

#st.text(module_path)
import reading
import modifications
import utils
 
st.title("Página de Búsqueda")


dataset_name,file_route,delimiter,encoding = utils.choose_dataset()

#st.text(file_route)
#st.text(delimiter)

columns_list = reading.ret_columns_list(file_route,delimiter,encoding)
column = st.selectbox("Elige la columna: ", columns_list)