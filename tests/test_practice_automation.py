import pytest
from playwright.sync_api import Page
from utils.excel_utils import leer_datos_excel_practica
from datetime import datetime
import os

@pytest.mark.parametrize("data", leer_datos_excel_practica())
def test_form_practice(page: Page, data):

    page.goto("https://practice-automation.com/form-fields/")
    page.set_viewport_size({"width": 1920, "height": 1080})
    page.wait_for_load_state("load")
    page.wait_for_timeout(300)

    # Llenar campo de nombre
    page.fill("#name-input", data["name"])
    page.wait_for_timeout(200)
    
    # Llenar campo de contraseña
    page.fill("input[type='password']", data["password"])
    page.wait_for_timeout(200)
    
    # Seleccionar checkbox (drink)
    if data["checkboxes"] == "Water":
        page.click("#drink2", force=True)
    elif data["checkboxes"] == "Milk":
        page.click("#drink5", force=True)
    elif data["checkboxes"] == "Ctrl-Alt-Delight":
        page.click("#drink1", force=True)
    page.wait_for_timeout(200)
    
    # Seleccionar radio button (color)
    if data["radiobuttons"] == "Red":
        page.click("#color1", force=True)
    elif data["radiobuttons"] == "Green":
        page.click("#color2", force=True)
    elif data["radiobuttons"] == "Blue":
        page.click("#color3", force=True)
    page.wait_for_timeout(200)
    
    # Seleccionar opción del dropdown de automation
    page.select_option("#automation", data["select"])
    page.wait_for_timeout(200)
    
    # Llenar campo de email
    page.fill("#email", data["Email"])
    page.wait_for_timeout(200)
    
    # Llenar campo de message
    page.fill("#message", data["Message"])
    page.wait_for_timeout(200)
    
    # Imprimir datos del formulario antes de enviar
    print("\n" + "="*80)
    print("DATOS ENVIADOS AL FORMULARIO PRACTICE AUTOMATION")
    print("="*80)
    print(f"Nombre: {data['name']}")
    print(f"Contraseña: {data['password']}")
    print(f"Bebida/Checkboxes: {data['checkboxes']}")
    print(f"Color/RadioButtons: {data['radiobuttons']}")
    print(f"Automatización/Select: {data['select']}")
    print(f"Email: {data['Email']}")
    print(f"Mensaje: {data['Message']}")
    print("="*80 + "\n")
    
    # Tomar screenshot antes del submit
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
    screenshot_name = f"practice_automation_{data['name']}_{timestamp}.png"
    screenshot_path = os.path.join(os.path.dirname(__file__), "..", "screenshots", screenshot_name)
    os.makedirs(os.path.dirname(screenshot_path), exist_ok=True)
    page.screenshot(path=screenshot_path)
    print(f"Screenshot guardado: {screenshot_name}")
    
    # Enviar formulario
    page.click("text=Submit")


    page.wait_for_timeout(1000)
