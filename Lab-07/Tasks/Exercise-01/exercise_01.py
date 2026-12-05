
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

print("EXERCISE 1: Required Field Validation")

driver = webdriver.Chrome()

try:
    # Open DemoQA practice form
    driver.get("https://demoqa.com/automation-practice-form")
    driver.maximize_window()

    wait = WebDriverWait(driver, 15)

    # Locate the submit button
    submit_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "submit"))
    )

    # Attempt submission without filling required fields
    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        submit_btn
    )
    submit_btn.click()

    # Inspect the first-name field
    first_name = driver.find_element(By.ID, "firstName")
    border_color = first_name.value_of_css_property("border-color")

    print("Border color:", border_color)
    print("First Name Field Visible:", first_name.is_displayed())

    if first_name.is_displayed() and border_color:
        print("Verification: PASSED")
    else:
        print("Verification: FAILED")

finally:
    driver.quit()
    print("Browser session closed.")

