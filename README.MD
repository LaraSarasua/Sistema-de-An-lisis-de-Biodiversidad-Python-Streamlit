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
* **Segunda etapa:** ????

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
│   ├── reading.py
│   ├── validaciones.py
    ├── eliminaciones.py
│   ├── modificaciones.py
│   └── utils.py
├── notebooks/               # Jupyter Notebooks para pruebas
├── logs/                    # Archivos de log
│   └── operations.log
├── app/                     # Aplicación Streamlit
│   ├── app.py
│   └── pages/
├── requirements.txt
└── README.md
```

---

## ⚙️ Requisitos

* Python 3.13
* pip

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

### 📓 Notebooks (Ejercicios 2 a 7)

Ejecutar Jupyter Notebook:

```bash
jupyter notebook
```

Luego abrir los archivos dentro de la carpeta `notebooks/`.

---

### 🌐 Aplicación Streamlit (Ejercicio 8)

Desde la carpeta raíz del proyecto ejecutar:

```bash
streamlit run app/app.py
```

Esto abrirá la aplicación en el navegador.

---

## 🧪 Funcionalidades Implementadas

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

---

## 📝 Consideraciones

* No se incluyen datasets en el repositorio según lo indicado por la cátedra.
* Se utilizan únicamente librerías estándar de Python (`csv`, `json`) en la primera etapa.
* El código está organizado de forma modular para facilitar su mantenimiento.

---

## 📄 Licencia

Este proyecto se distribuye bajo la licencia especificada en el archivo `LICENSE`.

---

