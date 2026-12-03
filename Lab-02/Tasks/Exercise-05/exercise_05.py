
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Launch Chrome browser
driver = webdriver.Chrome()

try:
    # Open W3Schools HTML Forms page
    driver.get("https://www.w3schools.com/html/html_forms.asp")
    time.sleep(3)

    print("Website:", driver.title)

    # Locate all text input fields using CSS Selector
    text_inputs = driver.find_elements(
        By.CSS_SELECTOR, "input[type='text']"
    )

    # Display total number of text input fields
    print("Total text input fields found:", len(text_inputs))

    # Display identifying attributes of each input field
    for index, field in enumerate(text_inputs, start=1):
        print(f"\nInput Field {index}")
        print("ID:", field.get_attribute("id"))
        print("Name:", field.get_attribute("name"))
        print("Type:", field.get_attribute("type"))

finally:
    # Close browser
    driver.quit()
    print("\nBrowser session closed.")

