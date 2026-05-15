import streamlit as st
from pathlib import Path
import csv


ruta_base = Path(__file__).parent.parent.parent
log_path = ruta_base / "logs" / "operations.log"

def count_log(path):
    with open(path,"r",encoding="utf-8")as file:
          
          reader=csv.reader(file,delimiter="|")

          return sum(1 for _ in reader)

st.title("📋 Operations Logs")

amount=count_log(log_path)

header = ["Fecha", "Dataset", "Operación", "Cantidad", "Estado"]

if "page" not in st.session_state:
    st.session_state["page"]=0

page_size=10
page= st.session_state["page"]

start=page*page_size
end=start+page_size
page_rows=[]
with open(log_path,"r",encoding="utf-8")as file:
    reader=csv.reader(file,delimiter="|")
    
    for i,row in enumerate(reader):
        
        if i<start:
            continue
        if i>= end:
            break
        row_clean=[elem.strip() for elem in row]
        row_clean=row_clean +[""]*(5-len(row_clean))
        
        page_rows.append(row_clean)

st.table([header]+page_rows)

total_page=(amount+page_size-1)//page_size

c1,c2,c3=st.columns(3)

with c1:
     if st.button("⬅️")and st.session_state["page"]>0:
        st.session_state["page"]-=1
        st.rerun()

with c2:
     st.write(f"Pagina {st.session_state['page']+1}de {total_page}")
with c3:        
     if st.button("➡️")and st.session_state["page"]<total_page-1:
        st.session_state["page"]+=1
        st.rerun()


        
        