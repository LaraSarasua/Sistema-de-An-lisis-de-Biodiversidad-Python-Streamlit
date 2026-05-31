import streamlit as st
import csv
import utilstreamlit



st.title("📋 Operations Logs")

amount=utilstreamlit.count_log(utilstreamlit.log_path)



if "page" not in st.session_state:
    st.session_state["page"]=0

page_size=10
page= st.session_state["page"]

start=page*page_size
end=start+page_size
page_rows=[]
with open(utilstreamlit.log_path,"r",encoding="utf-8")as file:
    reader=csv.reader(file,delimiter="|")
    ##guardo en ram solo  las 10 filas que corresponden a la pagina
    for i,row in enumerate(reader):
        
        if i<start:
            continue
        if i>= end:
            break
        row_clean=[elem.strip() for elem in row]
        row_clean=row_clean +[""]*(5-len(row_clean))
        
        page_rows.append(row_clean)

st.table([utilstreamlit.header]+page_rows)

total_page=(amount+page_size-1)//page_size

c1,c2,c3=st.columns(3)

with c1:
     if st.button("⬅️")and st.session_state["page"]>0:
        st.session_state["page"]-=1
        st.rerun()
with c2:
     st.write(f"Pagina {st.session_state['page']+1} de {total_page}")
with c3:        
     if st.button("➡️")and st.session_state["page"]<total_page-1:
        st.session_state["page"]+=1
        st.rerun()


        
        