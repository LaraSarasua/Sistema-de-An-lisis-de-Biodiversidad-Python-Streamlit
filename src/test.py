from deletion import delete_record_by_id
from deletion import delete_records_by_values


# 📌 Ruta COMPLETA (la tuya)
input_path = r"C:\Users\Lara\OneDrive\Desktop\Cosas facu\Seminario\Proyecto Integrador\code\raw_datasets\Colección Ornitológica del IADIZA-CCT CONICET Mendoza IADIZA-COI\occurrence.txt"

# 📌 Configuración del dataset
delimiter = "\t"
encoding = "utf-8"

# 📌 IMPORTANTE: elegir un ID que exista en el archivo
# 👉 podés abrir el .txt y copiar uno real
id_column = "gbifID"
id_value = "1660908055"   # ⚠️ cambiá esto por uno real del dataset

# 🚀 Ejecutar
deleted = delete_record_by_id(
    input_path,
    id_column,
    id_value,
    delimiter,
    encoding
)

print("Deleted records:", deleted)

input_path = r"C:\Users\Lara\OneDrive\Desktop\Cosas facu\Seminario\Proyecto Integrador\code\raw_datasets\Colección Ornitológica del IADIZA-CCT CONICET Mendoza IADIZA-COI\occurrence.txt"

# 📌 Configuración (MUY importante)
delimiter = "\t"
encoding = "utf-8"

# 📌 Columna real del dataset
column = "countryCode"

# 📌 Valores a eliminar
values = ["AR"]

# 🚀 Ejecutar
deleted = delete_records_by_values(
    input_path,
    column,
    values,
    delimiter,
    encoding
)

print("Deleted:", deleted)


