# 🧬 Trabajo Integrador 2026

## Seminario de Lenguajes — Opción Python

---

## 👥 Integrantes del Grupo

* Emanuel Villarreal
* Lautaro Manuel Trueba
* Francisco Simón Rodríguez Ottenheimer
* Katerina Zanek
* Lara Sarasua

---

## 📌 Descripción del Proyecto

Este proyecto consiste en el desarrollo de una aplicación para el análisis y visualización de datos de biodiversidad, utilizando datasets basados en el estándar **Darwin Core**.

El trabajo se divide en dos etapas:

* **Primera etapa:** análisis, exploración, validación y procesamiento de datasets.
* **Segunda etapa:** desarrollo de una interfaz interactiva para la visualización y consulta de los datos procesados. En esta etapa se diseñará la aplicación utilizando Streamlit, integrando los datasets previamente procesados y creando diferentes secciones para explorar, filtrar, operaciones de inserción, actualización y eliminacion y mostrar información relevante sobre los datos de biodiversidad del sistema.

El objetivo es aplicar conceptos de programación en Python, manipulación de datos y desarrollo de interfaces gráficas.

---

## 🌎 Sobre Darwin Core

Darwin Core es un estándar internacional que permite estructurar datos de biodiversidad de forma consistente.

Define campos como:

* `scientificName` (nombre científico)
* `decimalLatitude` / `decimalLongitude` (ubicación geográfica)
* `eventDate` (fecha del registro)
* `countryCode` (país)

Esto facilita el intercambio, análisis e integración de datos biológicos provenientes de distintas fuentes.

---

## 📁 Estructura del Proyecto

```
/
├── documentation/           # Documentación de datasets (.md)
├── raw_datasets/            # Datasets originales (NO incluidos en el repo)
├── processed_datasets/      # Datasets procesados (NO incluidos en el repo)
├── src/                     # Código fuente en Python
│   ├── __init__.py
│   ├── deletion.py
│   ├── insertion.py
│   ├── modifications.py
│   ├── reading.py
│   ├── register.py
│   ├── utils.py
│   └── validation.py
├── notebooks/               # Jupyter Notebooks para pruebas
│   └── crear_proccesed.ipynb
├── logs/                    # Archivos de log
│   └── operations.log
├── app/                     # Aplicación Streamlit
│   ├── app.py
│   ├── utilstreamlit.py
│   ├── modules/
│   ├── .streamlit/
│   └── pages/
│       ├── 01_main.py
│       ├── 02_system_operations.py
│       ├── 03_search.py
│       ├── 04_visualization.py
│       ├── 05_records_management.py
│       ├── 06_exploration.py
│       └── 07_data_sheet.py
├── requirements.txt
├── README.md
├── LICENSE.md
└── .gitignore
```

---

## ⚙️ Requisitos

* Python 3.13
* pip
* Tener a mano los [datasets](https://archivos.linti.unlp.edu.ar/index.php/s/rPG30E5wUwy6Xbo) a procesar. 

---

## 🔧 Instalación

1. Clonar el repositorio:

```bash
CON SSH

git clone <git@gitlab.catedras.linti.unlp.edu.ar:python-2026/proyectos/grupo33/code.git>
cd <NOMBRE_DEL_PROYECTO>
```

2. Crear entorno virtual:

```bash
python -m venv .venv
```

3. Activar entorno virtual:

* En Windows:

```bash
.venv\Scripts\activate
```

* En Linux/Mac:

```bash
source .venv/bin/activate
```

4. Instalar dependencias:

```bash
pip install -r requirements.txt
```

---

## ▶️ Ejecución

### 📓 Notebooks (Primera parte, ejercicios 2 a 7)

Ejecutar Jupyter Notebook:

```bash
jupyter notebook
```

Luego abrir los archivos dentro de la carpeta `notebooks/`.

---

### 🌐 Aplicación Streamlit (Primera parte, ejercicio 8 y totalidad de la Segunda parte)

Para la segunda parte utilizaremos los datasets procesados, donde se eliminarán las columnas completamentes nulas, registros duplicados y se convertirá a NaN los datos inválidos para las columnas fecha, código de país e incertidumbre.

Para esto abrir jupyter notebook y ejecutar el notebook que se encuentra en notebooks/crear_proccesed.ipynb

Luego, desde la carpeta raíz del proyecto ejecutar:

```bash
streamlit run app/app.py
```

Esto abrirá la aplicación en el navegador.

---

## 🧪 Funcionalidades Implementadas

## Primera parte

### ✔️ Ejercicio 1

* Documentación de datasets en formato Markdown.

### ✔️ Ejercicio 2

* Lectura de datasets utilizando la librería `csv`.
* Obtención de columnas, registros y estadísticas básicas.

### ✔️ Ejercicio 3

* Validación de datos:

  * Coordenadas geográficas
  * Fechas
  * Duplicados
  * Valores inválidos

### ✔️ Ejercicio 4

* Inserción de nuevos registros en datasets.

### ✔️ Ejercicio 5

* Actualización de registros existentes.

### ✔️ Ejercicio 6

* Eliminación de registros según distintos criterios.

### ✔️ Ejercicio 7

* Registro de operaciones (logging).

### ✔️ Ejercicio 8

* Aplicación base en Streamlit:

  * Página de inicio
  * Estado del sistema (logs)

## Segunda parte

### ✔️ Ejercicio 1 

* Carga y selección de datasets

### ✔️ Ejercicio 2 

* Página de búsqueda
  * Implementación de búsqueda por texto libre.
  * Filtros combinables:
  * Tabla interactiva con varias características.
  * Resumen estadístico.
* Las columnas relevantes son: id, nombre científico, código de país/país, fecha, provincia, observador, reino, familia, sexo, referencias, licencia, latitud y longitud. La justificación para la elección de estas columnas son las siguientes:
  * id : La clave primaria
  * nombre cientifico, codigo de país/pais, fecha, provincia/"" y observador : Son las columnas que el usuario puede ingresar o seleccionar un valor para filtrar
  * observador, reino, familia, sexo, referencias, latitud/"" y longitud/"": Estas columnas tienen información directa sobre la especie a buscar 
  * licencia : la licencia sujeta a la especie, importante para su distribución 

### ✔️ Ejercicio 3 

* Página de visualización
  * Gráficos estadísticos 
  * Visualizaciones implementadas
  * Tabla comparativa entre datasets

### ✔️ Ejercicio 4 

* Gestión de registros
  * Formularios para:
    * Inserción de registros
    * Modificación de registros
    * Eliminación de registros
* Validaciones
* Filtros avanzados sobre logs

### ✔️ Ejercicio 5 

* Exploración de datasets
  * Visualización general de datasets disponibles.
  * Comparación global entre datasets.
  * Visualización de documentación Markdown desde documentation/.

### ✔️ Ejercicio 6 

* Página de ficha de datos
  * Mapa interactivo utilizando folium.
  * Visualización geográfica de ocurrencia.
  * Ficha descriptiva de observaciones seleccionadas.
  * Visualización multimedia.

---

## 📝 Consideraciones

* No se incluyen datasets en el repositorio según lo indicado por la cátedra.
* Se utilizan únicamente librerías estándar de Python (`csv`, `json`) en la primera etapa.
* El código está organizado de forma modular para facilitar su mantenimiento.
* La segunda etapa reutiliza las funciones desarrolladas previamente para validación, inserción, actualización y eliminación de registros.
* Los datasets utilizados en la aplicación corresponden a los archivos generados en processed_datasets durante la primera etapa.
* Se utiliza st.session_state para mantener información compartida entre páginas y conservar el estado de la aplicación durante la sesión.

---

## 📄 Licencia

Este proyecto se distribuye bajo la licencia especificada en el archivo `LICENSE`.

---

