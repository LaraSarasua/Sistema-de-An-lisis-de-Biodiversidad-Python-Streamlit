import sys
import utilstreamlit
from pathlib import Path
#configuracion de sys path
module_path = Path(__file__).resolve().parent.parent.parent / "src"

if str(module_path) not in sys.path:
    sys.path.append(str(module_path))

import streamlit as st
import insertion
import modifications
import deletion
from datetime import datetime
from utilstreamlit import generate_dataframe
from utils import get_path_delim
import validation
import csv

dataset_fields = {
    "Iadiza": insertion.list_iadiza,
    "Inaturalist": insertion.list_inaturalist,
    "Xeno-canto": insertion.list_xeno,
}


if "current_dataset" not in st.session_state:
    st.error("No hay dataset seleccionado. Por favor seleccioná uno desde el menú lateral.")
    st.stop()

dataset_name = st.session_state["current_dataset"]

dataset_path, dataset_delimiter = get_path_delim(dataset_name)

if dataset_path is None:
    dataset_path, dataset_delimiter = get_path_delim(dataset_name, use_raw=True)

if dataset_path is None:
    st.error(f"No se encontró el archivo del dataset '{dataset_name}'.")
    st.stop()

df = generate_dataframe(dataset_name)



st.title("Gestión de Registros")

col1, col2 = st.columns(2)

with col1:
    st.metric("Dataset activo", dataset_name)

with col2:
    st.metric("Cantidad de registros", len(df))



tab_insert, tab_update, tab_delete = st.tabs(
    [" + Insertar", " * Modificar", " - Eliminar"]
)


#Ejercicios 4.A, 4.B, 4.C

with tab_insert:

    st.subheader("Nuevo registro")

    fields = dataset_fields.get(dataset_name, [])

    if not fields:
        st.warning("No se encontraron campos definidos para este dataset.")
    else:
        with st.form("insert_form"):

            record = insertion.generate_empty_record(fields)

            #Campos obligatorio
            required = set(insertion.required_fields)

            for field in fields:

                translated_field = utilstreamlit.TRANSLATIONS.get(field, field)
                label = (
                    f"{translated_field}*"
                    if field in required
                    else translated_field
                )
                record[field] = st.text_input(label, key=f"insert_{field}")

            st.caption("Los campos marcados con * son obligatorios!.")

            submit_insert = st.form_submit_button("Insertar registro")

        if submit_insert:

            # Validacion con mensajes de error por campo (4C)
            errors = []

            for field in insertion.required_fields:
                if field in record and str(record.get(field, "")).strip() == "":
                    errors.append(f"El campo **{translated_field}** es obligatorio y está vacío.")

            for field in insertion.date_fields:
                value = str(record.get(field, "")).strip()
                if value and not validation.date_validation(value):
                    errors.append(
                        f"El campo **{translated_field}** tiene un formato de fecha inválido: `{value}`."
                    )

            if "countryCode" in record:
                value = str(record.get("countryCode", "")).strip()
                if value and not validation.countrycode_validation(value):
                    errors.append(
                        f"El campo **countryCode** contiene un código de país inválido: `{value}`."
                    )

            if errors:
                for error in errors:
                    st.error(error)
            else:
                # Escritura del nuevo registro
                try:
                    # Generamos ID y preparamos el registro
                    new_id, id_field = insertion.generate_new_id(
                        dataset_path, dataset_delimiter
                    )
                    full_record = insertion.prepare_record(new_id, id_field, record)

                    # Escribimos en el archivo procesado

                    existing_records = []

                    with open(dataset_path, "r", encoding="utf-8", newline="") as f:
                        reader = csv.DictReader(f, delimiter=dataset_delimiter)
                        full_header = reader.fieldnames
                        for row in reader:
                            existing_records.append(row)

                    existing_records.append(full_record)

                    with open(dataset_path, "w", encoding="utf-8", newline="") as f:
                        writer = csv.DictWriter(
                            f, fieldnames=full_header, delimiter=dataset_delimiter
                        )
                        writer.writeheader()
                        for row in existing_records:
                            writer.writerow(row)

                    st.success(
                        f"Registro insertado correctamente con ID `{new_id}`."
                    )
                    st.cache_data.clear()

                except Exception as e:
                    st.error(f"Error al insertar el registro: {e}")


#Ejercicios 4B + 4C


with tab_update:

    st.subheader("Buscar registro para modificar")

    # 4B busqueda por identificador
    id_column = df.columns[0]  #0 pq es la primera columna del dataset(id)

    translated_id = utilstreamlit.TRANSLATIONS.get(
        id_column,
        id_column
    )

    search_value = st.text_input(
        f"Ingresa el valor del identificador ({translated_id})",
        key="update_search_value",
    )

    if st.button("Buscar", key="btn_search_update"):

        if not search_value.strip():
            st.warning("Ingresá un valor para buscar.")
        else:
            filters = {id_column: search_value.strip()}
            results = modifications.search_records(df, filters)

            if len(results) == 0:
                st.error(
                    f"No se encontró ningún registro con {id_column} = `{search_value}`."
                )
                # Limpiar resultados anteriores si los hay
                st.session_state.pop("update_results", None)
            else:
                st.success(f"Se encontró el registro.")
                st.session_state["update_results"] = results

    # 4C Formulario editable con valores actuales como default
    if (
        "update_results" in st.session_state
        and len(st.session_state["update_results"]) > 0
    ):

        st.divider()
        st.subheader("Editar registro")

        record = st.session_state["update_results"][0]

        with st.form("update_form"):

            updates = {}

            for key, value in record.items():

                translated_key = utilstreamlit.TRANSLATIONS.get(
                    key,
                    key
                )

                new_value = st.text_input(
                    translated_key, 
                    value=str(value) if value is not None else ""
                )
                # Solo registrar campos que realmente cambiaron
                if str(value) != str(new_value):
                    updates[key] = new_value

            submit_update = st.form_submit_button("Guardar cambios")

        if submit_update:

            if len(updates) == 0:
                st.warning("No se realizaron modificaciones.")

            else:
                # Validar nuevos valores antes de aplicar 4C
                try:
                    modifications._validate_updates(updates)

                    id_value = record[id_column]

                    result = modifications.update_multiple_records(
                        route=dataset_path,
                        delim=dataset_delimiter,
                        enc="utf-8",
                        id_record=id_value,
                        new_values=updates,
                    )

                    st.success(result)

                    # Resumen de lo que se modificó en el registro
                    st.subheader("Resumen de cambios aplicados")

                    resumen_data = []
                    for campo, nuevo_valor in updates.items():
                        valor_anterior = str(record.get(campo, ""))

                        translated_field = utilstreamlit.TRANSLATIONS.get(
                            campo,
                            campo
                        )
                        resumen_data.append(
                            {
                                "Campo": translated_field,
                                "Valor anterior": valor_anterior,
                                "Nuevo valor": str(nuevo_valor),
                            }
                        )

                    st.table(resumen_data)

                    # Limpio resultados para evitar repetidos
                    st.session_state.pop("update_results", None)
                    st.cache_data.clear()

                except ValueError as error:
                    st.error(f"Error de validación: {error}")


#Ejercicio 4d


with tab_delete:

    st.subheader("Eliminar registros")

    delete_mode = st.radio(
        "Modo de eliminación",
        ["Por ID", "Por valores", "Por condición"],
        key="delete_mode_radio",
    )

    # elim por id
    if delete_mode == "Por ID":

        id_col_del = st.selectbox(
            "Columna identificadora",
            df.columns,
            format_func=lambda col: utilstreamlit.TRANSLATIONS.get(col, col)
        )

        id_value_del = st.text_input("Valor del ID", key="delete_id_value")

        if id_value_del.strip():

            preview = df[df[id_col_del].astype(str) == id_value_del.strip()]

            if len(preview) == 0:
                st.info("No se encontraron registros con ese ID.")
            else:
                # Vista previa antes de elimnar la eliminacion
                st.warning(f"Se eliminarán **{len(preview)}** registro(s).")
                st.dataframe(preview, use_container_width=True)

                confirm_id = st.checkbox(
                    "Confirmo que deseo eliminar estos registros",
                    key="confirm_id",
                )

                if confirm_id and st.button("Eliminar por ID", key="btn_delete_id"):
                    deleted = deletion.delete_record_by_id(
                        dataset_path,
                        id_col_del,
                        id_value_del.strip(),
                        dataset_delimiter,
                        "utf-8",
                    )

                    if deleted:
                        st.success(f"Registros eliminados: {deleted}")
                    else:
                        st.error("No se eliminó ningún registro.")

                    st.cache_data.clear()

    #elimino por valores

    elif delete_mode == "Por valores":

        column_val = st.selectbox(
            "Columna",
            df.columns,
            format_func=lambda col : utilstreamlit.TRANSLATIONS.get(col, col)
        )

        values_input = st.text_area(
            "Valores a eliminar (separados por coma)",
            key="delete_values_input",
        )

        if values_input.strip():

            values_list = [v.strip() for v in values_input.split(",") if v.strip()]

            preview = df[df[column_val].astype(str).isin(values_list)]

            if len(preview) == 0:
                st.info("No se encontraron registros con esos valores.")
            else:
                # Vista previa antes de elimanr
                st.warning(f"Se eliminarán **{len(preview)}** registro(s).")
                st.dataframe(preview, use_container_width=True)

                confirm_vals = st.checkbox(
                    "Confirmo que deseo eliminar estos registros",
                    key="confirm_values",
                )

                if confirm_vals and st.button(
                    "Eliminar por valores", key="btn_delete_values"
                ):
                    deleted = deletion.delete_records_by_values(
                        dataset_path,
                        column_val,
                        values_list,
                        dataset_delimiter,
                        "utf-8",
                    )

                    if deleted:
                        st.success(f"Registros eliminados: {deleted}")
                    else:
                        st.error("No se eliminó ningún registro.")

                    st.cache_data.clear()

    #elimino por condición

    else:

        column_cond = st.selectbox(
            "Columna",
            df.columns,
            format_func=lambda col : utilstreamlit.TRANSLATIONS.get(col, col)
        )

        operator = st.selectbox(
            "Operador",
            ["==", "!=", ">", ">=", "<", "<="],
            key="condition_operator",
        )

        value_cond = st.text_input(
            "Valor de comparación",
            key="condition_value",
        )

        if value_cond.strip():

            # Vista previa de los registros a eliminar segun la condicion ingresada
            try:
                col_series = df[column_cond].astype(str)

                try:
                    col_num = df[column_cond].apply(
                        lambda x: float(str(x)) if str(x).strip() != "" else None
                    )
                    val_num = float(value_cond.strip())
                    use_numeric = True
                except (ValueError, TypeError):
                    use_numeric = False

                if use_numeric:
                    ops_num = {
                        "==": col_num == val_num,
                        "!=": col_num != val_num,
                        ">": col_num > val_num,
                        ">=": col_num >= val_num,
                        "<": col_num < val_num,
                        "<=": col_num <= val_num,
                    }
                    mask = ops_num.get(operator, col_num == val_num)
                else:
                    ops_str = {
                        "==": col_series == value_cond.strip(),
                        "!=": col_series != value_cond.strip(),
                        ">": col_series > value_cond.strip(),
                        ">=": col_series >= value_cond.strip(),
                        "<": col_series < value_cond.strip(),
                        "<=": col_series <= value_cond.strip(),
                    }
                    mask = ops_str.get(operator, col_series == value_cond.strip())

                preview_cond = df[mask]

                if len(preview_cond) == 0:
                    st.info("No se encontraron registros que cumplan esa condición.")
                else:
                    # Vista previa antes de elimnar (PREGUNTAR SI SE PUEDE MODULAR POR REPETICION)
                    st.warning(
                        f"Se eliminarán **{len(preview_cond)}** registro(s) donde "
                        f"`{column_cond}` {operator} `{value_cond}`."
                    )
                    st.dataframe(preview_cond, use_container_width=True)

                    confirm_cond = st.checkbox(
                        "Confirmo que deseo eliminar estos registros",
                        key="confirm_condition",
                    )

                    if confirm_cond and st.button(
                        "Eliminar por condición", key="btn_delete_cond"
                    ):
                        deleted = deletion.delete_records_by_condition(
                            dataset_path,
                            column_cond,
                            operator,
                            value_cond.strip(),
                            dataset_delimiter,
                            "utf-8",
                        )

                        if deleted:
                            st.success(f"Registros eliminados: {deleted}") #esto tambien se podra modular?
                        else:
                            st.error("No se eliminó ningún registro.")

                        st.cache_data.clear()

            except Exception as e:
                st.error(f"Error al generar la vista previa: {e}")