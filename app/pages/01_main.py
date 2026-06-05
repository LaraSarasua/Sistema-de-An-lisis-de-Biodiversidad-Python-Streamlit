import streamlit as st

st.set_page_config(page_title="BioData Explorer", layout="centered")

# iitulo
st.title("🌿 Trabajo Integrador - Seminario de python")

# Descripcion
st.markdown("""
### ¿Qué es esta aplicación?

Esta aplicación permite explorar, analizar y validar datos de biodiversidad
provenientes de distintas fuentes. Su objetivo es facilitar la comprensión
y limpieza de datasets biológicos para obtener información confiable.

El análisis de datos de biodiversidad es fundamental para:
- comprender la distribución de especies
- detectar cambios ambientales
- tomar decisiones de conservación
""")

# Darwin Core
st.markdown("""
### 📚 ¿Qué es el estándar Darwin Core?

El **Darwin Core** es un estándar internacional que define un conjunto de términos
para describir datos sobre biodiversidad.

Se utiliza para:
- estandarizar la información biológica
- facilitar el intercambio de datos entre instituciones
- asegurar la calidad y consistencia de los registros
""")

# Instrucciones
st.markdown("""
### 🧭 ¿Cómo usar la aplicación?

- Usá el menú lateral para navegar entre las distintas páginas.
- Podrás:
  - visualizar datasets
  - filtrar registros
  - eliminar datos inválidos
  - analizar información de biodiversidad

Cada sección está diseñada para guiarte paso a paso en el procesamiento de los datos.
""")
