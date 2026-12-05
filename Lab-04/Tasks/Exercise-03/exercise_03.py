
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

print("EXERCISE 3: Prompt Dialog Handling")

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")
    driver.maximize_window()

    # Trigger the prompt dialog
    driver.find_element(By.ID, "promtButton").click()

    # Wait for prompt dialog
    WebDriverWait(driver, 10).until(EC.alert_is_present())

    # Switch to prompt dialog
    prompt = driver.switch_to.alert

    # Read prompt message
    print("Prompt Message:", prompt.text)

    # Enter your name
    student_name = "Krrish Parkash"
    prompt.send_keys(student_name)

    # Accept prompt
    prompt.accept()
    print("Prompt accepted.")

    # Read webpage response
    result = driver.find_element(By.ID, "promptResult")
    print("Prompt Response:", result.text)

    # Verify entered name appears in response
    if student_name in result.text:
        print("Verification: PASSED")
    else:
        print("Verification: FAILED")

finally:
    driver.quit()
    print("Browser session closed.")

