import pytest
from playwright.sync_api import sync_playwright

def test_inspect_form():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://demoqa.com/automation-practice-form")
        
        page.wait_for_timeout(1000)
        
        # Inspeccionar Hobbies checkboxes
        print("\n=== HOBBIES CHECKBOXES ===")
        all_checkboxes = page.locator("input[type='checkbox']")
        count = all_checkboxes.count()
        print(f"Total checkboxes en la página: {count}")
        
        for i in range(count):
            checkbox = all_checkboxes.nth(i)
            checkbox_id = checkbox.get_attribute("id")
            checkbox_value = checkbox.get_attribute("value")
            checkbox_name = checkbox.get_attribute("name")
            print(f"Checkbox {i}: id={checkbox_id}, value={checkbox_value}, name={checkbox_name}")
        
        # Inspeccionar labels de hobbies
        print("\n=== HOBBIES LABELS ===")
        hobbies_labels = page.locator("label[for*='hobbies']")
        hobbies_count = hobbies_labels.count()
        print(f"Total hobbies labels: {hobbies_count}")
        
        for i in range(hobbies_count):
            label = hobbies_labels.nth(i)
            label_for = label.get_attribute("for")
            label_text = label.inner_text()
            print(f"Label {i}: for={label_for}, text={label_text}")
        
        browser.close()

if __name__ == "__main__":
    test_inspect_form()
