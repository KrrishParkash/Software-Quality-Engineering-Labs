
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print("EXERCISE 5: Radio Button Selection")

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/automation-practice-form")
    driver.maximize_window()

    # Locate radio button labels
    male_label = driver.find_element(By.XPATH, "//label[@for='gender-radio-1']")
    female_label = driver.find_element(By.XPATH, "//label[@for='gender-radio-2']")

    # Select Male
    driver.execute_script("arguments[0].click();", male_label)

    male_radio = driver.find_element(By.ID, "gender-radio-1")
    female_radio = driver.find_element(By.ID, "gender-radio-2")

    print("Male Selected:", male_radio.is_selected())
    print("Female Selected:", female_radio.is_selected())

    # Select Female
    driver.execute_script("arguments[0].click();", female_label)

    print("After Selecting Female:")
    print("Male Selected:", male_radio.is_selected())
    print("Female Selected:", female_radio.is_selected())

    # Verify only one radio button is selected
    if not male_radio.is_selected() and female_radio.is_selected():
        print("Verification: PASSED")
    else:
        print("Verification: FAILED")

finally:
    driver.quit()
    print("Browser session closed.")

