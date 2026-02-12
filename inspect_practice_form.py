from playwright.sync_api import sync_playwright

def inspect_form():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://practice-automation.com/form-fields/")
        
        page.wait_for_timeout(2000)
        
        print("\n=== INSPECCIÓN DE CAMPOS ===\n")
        
        # Buscar email
        print("Buscando campos de EMAIL:")
        email_by_id = page.locator("#email")
        if email_by_id.count() > 0:
            print(f"✓ Encontrado por ID: #email")
            print(f"  Tag: {email_by_id.evaluate('el => el.tagName')}")
            print(f"  Type: {email_by_id.get_attribute('type')}")
            print(f"  Visible: {email_by_id.is_visible()}")
        
        email_by_xpath = page.locator("//input[@id='email']")
        if email_by_xpath.count() > 0:
            print(f"✓ Encontrado por XPath: //input[@id='email']")
        
        # Buscar message/textarea
        print("\nBuscando campos de MESSAGE/TEXTAREA:")
        textarea = page.locator("textarea")
        print(f"Total textarea en la página: {textarea.count()}")
        
        for i in range(textarea.count()):
            ta = textarea.nth(i)
            ta_id = ta.get_attribute("id")
            ta_name = ta.get_attribute("name")
            ta_placeholder = ta.get_attribute("placeholder")
            print(f"  Textarea {i}: id={ta_id}, name={ta_name}, placeholder={ta_placeholder}")
        
        # Buscar input con type=text o similar
        print("\nBuscando todos los inputs:")
        all_inputs = page.locator("input")
        print(f"Total inputs en la página: {all_inputs.count()}")
        
        # Buscar formulario
        print("\nBuscando formulario:")
        form = page.locator("form")
        print(f"Total forms: {form.count()}")
        
        if form.count() > 0:
            # Listar todos los campos del formulario
            form_inputs = form.locator("input, textarea, select")
            print(f"Campos en el formulario: {form_inputs.count()}")
            
            for i in range(form_inputs.count()):
                field = form_inputs.nth(i)
                tag = field.evaluate("el => el.tagName")
                field_id = field.get_attribute("id")
                field_type = field.get_attribute("type")
                field_name = field.get_attribute("name")
                print(f"  Campo {i}: <{tag}> id={field_id}, type={field_type}, name={field_name}")
        
        browser.close()

if __name__ == "__main__":
    inspect_form()
