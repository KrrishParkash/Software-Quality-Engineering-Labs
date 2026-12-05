
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

print("EXERCISE 2: Explicit Wait")

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")
    driver.maximize_window()

    # Wait until the button becomes clickable
    wait = WebDriverWait(driver, 15)

    button = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    button.click()
    print("Button clicked after it became clickable.")

    # Wait until the color change element becomes visible
    element = wait.until(
        EC.visibility_of_element_located((By.ID, "colorChange"))
    )

    print("Color Change Element Visible:", element.is_displayed())
    print("Color Change Element Text:", element.text)

    if element.is_displayed() and button.is_enabled():
        print("Verification: PASSED")
    else:
        print("Verification: FAILED")

finally:
    driver.quit()
    print("Browser session closed.")

