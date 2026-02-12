import openpyxl
import os

def obtener_ruta_excel():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_dir, "data", "datos_formularios.xlsx")

def leer_datos_excel():
    ruta = obtener_ruta_excel()
    workbook = openpyxl.load_workbook(ruta)
    sheet = workbook["Datos"]

    datos = []
    for row in sheet.iter_rows(min_row=2, values_only=True):
        datos.append({
            "first_name": row[0],
            "last_name": row[1],
            "email": row[2],
            "phone": row[3],
            "subjects": row[4],
            "address": row[5],
            "gender": row[6],
            "hobbies": row[7],
            "current_address": row[8],
            "state": row[9],
            "city": row[10]
        })
    return datos

def leer_datos_excel_practica():
    ruta = obtener_ruta_excel()
    workbook = openpyxl.load_workbook(ruta)
    sheet = workbook["Datos2"]

    datos = []
    for row in sheet.iter_rows(min_row=2, values_only=True):
        datos.append({
            "name": row[0],
            "password": row[1],
            "checkboxes": row[2],
            "radiobuttons": row[3],
            "select": row[4],
            "Email": row[5],
            "Message": row[6] if len(row) > 6 else ""
        })
    return datos
