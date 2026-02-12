import openpyxl
import os

base_dir = os.path.dirname(os.path.abspath(__file__))
ruta = os.path.join(base_dir, "data", "datos_formularios.xlsx")

wb = openpyxl.load_workbook(ruta)

# Mostrar Datos
print('Contenido de la hoja Datos (DemoQA):')
print('-' * 80)
sheet = wb['Datos']
for i, row in enumerate(sheet.iter_rows(values_only=True), 1):
    print(f'Fila {i}: {row}')

print('\n')

# Mostrar Datos2
print('Contenido de la hoja Datos2 (Practice Automation):')
print('-' * 80)
sheet2 = wb['Datos2']
for i, row in enumerate(sheet2.iter_rows(values_only=True), 1):
    print(f'Fila {i}: {row}')
