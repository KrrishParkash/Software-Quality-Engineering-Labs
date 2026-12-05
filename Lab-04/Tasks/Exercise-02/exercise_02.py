

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

print("EXERCISE 2: Confirm Dialog Handling")

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")
    driver.maximize_window()

    # Trigger confirmation dialog
    driver.find_element(By.ID, "confirmButton").click()

    # Wait for confirmation dialog
    WebDriverWait(driver, 10).until(EC.alert_is_present())

    # Switch to confirmation dialog
    confirm = driver.switch_to.alert

    # Read confirmation message
    print("Confirm Text:", confirm.text)

    # Dismiss dialog by clicking Cancel
    confirm.dismiss()
    print("Confirm dialog dismissed.")

    # Read the result displayed on webpage
    result = driver.find_element(By.ID, "confirmResult")
    print("Page Result:", result.text)

    # Verify the result
    if "Cancel" in result.text:
        print("Verification: PASSED")
    else:
        print("Verification: FAILED")

finally:
    driver.quit()
    print("Browser session closed.")
