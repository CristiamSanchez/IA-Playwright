# 🤖 IA-Playwright: Automatización QA con Playwright y Excel

Proyecto de automatización de pruebas QA utilizando **Playwright** que ejecuta tests parametrizados mediante datos almacenados en archivos **Excel**. Automatiza formularios en dos sitios web: **DemoQA** y **Practice Automation**.

## ✨ Características

- ✅ **Automatización Multi-sitio**: Pruebas en DemoQA y Practice Automation
- 📊 **Datos desde Excel**: Parametrización de tests con `openpyxl`
- 🎬 **Grabación de videos**: Registro automático de cada test ejecutado
- 📸 **Screenshots automáticos**: Capturas antes de enviar formularios
- 🧪 **Framework modular**: Uso de `pytest` con fixtures compartidas
- 📝 **Reportes HTML**: Resultados detallados en `test-results/`
- ⚡ **Ejecución rápida**: Modo headless y headful disponible

## 🚀 Inicio Rápido

### 1️⃣ Requisitos previos
- Python 3.8+
- Git
- ~200 MB de espacio disco (navegadores Playwright)

### 2️⃣ Instalación

```bash
# Clonar repositorio
git clone https://github.com/CristiamSanchez/IA-Playwright.git
cd IA-Playwright

# Instalar dependencias Python
pip install -r requirements.txt

# Instalar navegadores Playwright
playwright install
```

### 3️⃣ Verificar configuración

```bash
# Verificar que los datos de Excel se cargan correctamente
python check_excel.py
```

Salida esperada:
```
Contenido de la hoja Datos (DemoQA):
Fila 1: ('first_name', 'last_name', 'email', ...)
Fila 2: ('Juan', 'Perez', 'juan@test.com', ...)

Contenido de la hoja Datos2 (Practice Automation):
Fila 1: ('Name', 'Password', 'CheckBoxes', ...)
Fila 2: ('Carlos', 'H0la123', 'Milk', ...)
```

## 🧪 Ejecutar Tests

```bash
# Ejecutar todos los tests (modo headless - sin interfaz)
pytest tests/ -v

# Ejecutar con navegador visible 🌐
pytest tests/ -v --headed

# Ejecutar DemoQA únicamente
pytest tests/test_demoqa.py -v --headed

# Ejecutar Practice Automation
pytest tests/test_practice_automation.py -v --headed

# Ejecución lenta (1 segundo entre acciones) para ver cada paso
pytest tests/ -v --headed --slowmo 1000

# Ver output de prints en la consola
pytest tests/ -v --headed -s
```

## 📁 Estructura del Proyecto

```
Excel-Python-Playwright-main/
├── tests/
│   ├── test_demoqa.py              # Tests para formulario DemoQA
│   └── test_practice_automation.py  # Tests para formulario Practice Automation
│
├── data/
│   └── datos_formularios.xlsx      # Datos parametrizados (2 hojas: Datos, Datos2)
│
├── utils/
│   └── excel_utils.py              # Funciones auxiliares para leer Excel
│
├── conftest.py                     # Configuración global de pytest y fixtures
├── check_excel.py                  # Script para validar datos de Excel
├── inspect_form.py                 # Herramienta para inspeccionar DemoQA
├── inspect_practice_form.py        # Herramienta para inspeccionar Practice Automation
├── requirements.txt                # Dependencias del proyecto
└── README.md                       # Este archivo
```

## 📊 Archivos de Salida

Después de ejecutar los tests, se generan automáticamente:

```
screenshots/          # Capturas PNG antes de enviar cada formulario
videos/              # Grabaciones MP4 de cada ejecución de test
test-results/        # Reporte HTML con resultados detallados
.pytest_cache/       # Cache de pytest
```

## 🛠️ Tecnologías Utilizadas

| Tecnología | Propósito |
|-----------|----------|
| **Playwright** | Automatización web multi-navegador |
| **Pytest** | Framework de testing y parametrización |
| **OpenPyXL** | Lectura/escritura de archivos Excel |
| **Python 3.13** | Lenguaje de programación |

## 📝 Datos de Prueba (Excel)

### Hoja "Datos" (DemoQA)
Campos: `first_name`, `last_name`, `email`, `phone`, `subjects`, `address`, `gender`, `hobbies`, `currentAddress`, `select`, `select2`

### Hoja "Datos2" (Practice Automation)
Campos: `Name`, `Password`, `CheckBoxes`, `RadioButtons`, `Select`, `Email`, `Message`

## 🔄 Flujo de Ejecución

1. **conftest.py** inicia el navegador con Playwright
2. **test_*.py** lee los datos de Excel mediante `openpyxl`
3. Parametriza cada test con cada fila de datos
4. Completa los formularios automáticamente
5. Genera screenshots y videos
6. Genera reportes en HTML

## 📊 Ejemplo de Resultado

```
============================= test session starts =============================
collected 4 items

tests/test_demoqa.py::test_form_demoqa[chromium-data0] PASSED            [ 25%]
tests/test_practice_automation.py::test_form_practice[chromium-data0] PASSED [ 50%]
tests/test_demoqa.py::test_form_demoqa[chromium-data1] PASSED            [ 75%]
tests/test_practice_automation.py::test_form_practice[chromium-data1] PASSED [100%]

============================== 4 passed in 43.64s =============================
```

## 🚀 Próximas Mejoras

- [ ] Agregar más sitios web para automatizar
- [ ] Integración con CI/CD (GitHub Actions, Jenkins)
- [ ] Reportes más detallados con capturas en HTML
- [ ] Manejo avanzado de excepciones
- [ ] Parallel test execution
- [ ] Integración con Allure Reports

## 👤 Autor

**Cristiam Sánchez**  
🔗 GitHub: [@CristiamSanchez](https://github.com/CristiamSanchez)

## 📄 Licencia

Este proyecto está disponible bajo la licencia MIT.

---

**¿Preguntas o mejoras?** Abre un issue en el repositorio. ✨


