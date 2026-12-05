
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print("EXERCISE 4: Checkbox State Verification")

driver = webdriver.Chrome()

try:
    driver.get("https://the-internet.herokuapp.com/checkboxes")
    driver.maximize_window()

    # Locate the first checkbox
    checkbox = driver.find_element(By.XPATH, "(//input[@type='checkbox'])[1]")

    # Check initial state
    initial_state = checkbox.is_selected()
    print("Initial State:", initial_state)

    # Click checkbox
    checkbox.click()
    after_first_click = checkbox.is_selected()
    print("After First Click:", after_first_click)

    # Click checkbox again
    checkbox.click()
    after_second_click = checkbox.is_selected()
    print("After Second Click:", after_second_click)

    # Verify the checkbox returns to its original state
    if after_first_click != initial_state and after_second_click == initial_state:
        print("Verification: PASSED")
    else:
        print("Verification: FAILED")

finally:
    driver.quit()
    print("Browser session closed.")

