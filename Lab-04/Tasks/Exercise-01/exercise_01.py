
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

print("EXERCISE 1: Simple Alert Handling")

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")
    driver.maximize_window()

    # Trigger the simple alert
    driver.find_element(By.ID, "alertButton").click()

    # Wait for the alert
    WebDriverWait(driver, 10).until(EC.alert_is_present())

    # Switch to alert
    alert = driver.switch_to.alert

    # Read alert message
    print("Alert Text:", alert.text)

    # Accept the alert
    alert.accept()

    print("Alert accepted.")
    print("Verification: PASSED")

finally:
    driver.quit()
    print("Browser session closed.")

