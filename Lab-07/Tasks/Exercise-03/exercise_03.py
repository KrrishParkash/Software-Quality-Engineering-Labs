
from selenium import webdriver
from selenium.webdriver.common.by import By

print("EXERCISE 3: Phone Number Validation")

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/automation-practice-form")
    driver.maximize_window()

    phone_field = driver.find_element(By.ID, "userNumber")

    # Enter alphabetical and numeric characters
    test_input = "abc123xyz"
    phone_field.send_keys(test_input)

    actual_value = phone_field.get_attribute("value")
    max_length = phone_field.get_attribute("maxlength")

    print("Test Input:", test_input)
    print("Actual Field Value:", actual_value)
    print("Maximum Length:", max_length)

    # Check whether alphabetical characters were accepted
    contains_letters = any(char.isalpha() for char in actual_value)

    if contains_letters:
        print("Alphabetic Characters Accepted: True")
        print("Verification: FAILED")
    else:
        print("Alphabetic Characters Accepted: False")
        print("Verification: PASSED")

finally:
    driver.quit()
    print("Browser session closed.")

