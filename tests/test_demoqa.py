import pytest
from playwright.sync_api import Page
from utils.excel_utils import leer_datos_excel
from datetime import datetime
import os

@pytest.mark.parametrize("data", leer_datos_excel())
def test_form_demoqa(page: Page, data):

    page.goto("https://demoqa.com/automation-practice-form", timeout=60000)
    page.set_viewport_size({"width": 1920, "height": 1080})
    page.wait_for_load_state("load")
    page.wait_for_timeout(500)  # Espera inicial para que cargue la página

    # Datos básicos
    page.fill("#firstName", data["first_name"])
    page.fill("#lastName", data["last_name"])
    page.fill("#userEmail", data["email"])
    page.fill("#userNumber", str(data["phone"]))
    page.wait_for_timeout(300)

    # Gender - usar selectores específicos por ID
    if data["gender"] == "Male":
        page.locator("#gender-radio-1").click(force=True)
    elif data["gender"] == "Female":
        page.locator("#gender-radio-2").click(force=True)
    elif data["gender"] == "Other":
        page.locator("#gender-radio-3").click(force=True)
    page.wait_for_timeout(300)

    # Subjects (autocompletar)
    page.locator("#subjectsInput").click()
    page.locator("#subjectsInput").fill(data["subjects"])
    page.keyboard.press("ArrowDown")
    page.keyboard.press("Enter")
    page.wait_for_timeout(300)
    
    # Hobbies - usar locators con force
    if data["hobbies"] == "Sports":
        page.locator("#hobbies-checkbox-1").click(force=True)
    elif data["hobbies"] == "Reading":
        page.locator("#hobbies-checkbox-2").click(force=True)
    elif data["hobbies"] == "Music":
        page.locator("#hobbies-checkbox-3").click(force=True)
    page.wait_for_timeout(300)

    # Current Address
    page.locator("#currentAddress").click()
    page.locator("#currentAddress").fill(data["current_address"])
    page.wait_for_timeout(300)

    # State (select) - hacer scroll y seleccionar
    page.evaluate("document.querySelector('#submit').scrollIntoView()")
    page.wait_for_timeout(500)
    
    # Seleccionar State
    state_input = page.locator("#state input")
    state_input.click(force=True)
    page.wait_for_timeout(400)
    state_input.fill(data['state'])
    page.wait_for_timeout(200)
    page.keyboard.press("ArrowDown")
    page.keyboard.press("Enter")
    page.wait_for_timeout(300)
    
    # City (select) - esperar a que se habilite después de seleccionar el estado
    page.wait_for_timeout(1000)  # Esperar a que se habilite el selector de ciudad
    city_input = page.locator("#city input")
    city_input.click(force=True)
    page.wait_for_timeout(400)
    city_input.fill(data['city'])
    page.wait_for_timeout(200)
    page.keyboard.press("ArrowDown")
    page.keyboard.press("Enter")
    page.wait_for_timeout(500)
    
    # Imprimir datos del formulario antes de enviar
    print("\n" + "="*80)
    print("DATOS ENVIADOS AL FORMULARIO DEMOQA")
    print("="*80)
    print(f"Nombre: {data['first_name']}")
    print(f"Apellido: {data['last_name']}")
    print(f"Email: {data['email']}")
    print(f"Teléfono: {data['phone']}")
    print(f"Género: {data['gender']}")
    print(f"Materias/Subjects: {data['subjects']}")
    print(f"Hobbies: {data['hobbies']}")
    print(f"Dirección: {data['current_address']}")
    print(f"Estado/State: {data['state']}")
    print(f"Ciudad/City: {data['city']}")
    print("="*80 + "\n")
    
    # Tomar screenshot antes del submit
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
    screenshot_name = f"demoqa_{data['first_name']}_{timestamp}.png"
    screenshot_path = os.path.join(os.path.dirname(__file__), "..", "screenshots", screenshot_name)
    os.makedirs(os.path.dirname(screenshot_path), exist_ok=True)
    page.screenshot(path=screenshot_path)
    print(f"Screenshot guardado: {screenshot_name}")
    
    # Submit
    page.locator("#submit").click(force=True)

    page.wait_for_timeout(2000)
