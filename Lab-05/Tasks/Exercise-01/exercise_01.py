
from selenium import webdriver
from selenium.webdriver.common.by import By

print("EXERCISE 1: Implicit Wait")

driver = webdriver.Chrome()

try:
    # Set a global implicit wait of 10 seconds
    driver.implicitly_wait(10)

    # Open DemoQA Dynamic Properties page
    driver.get("https://demoqa.com/dynamic-properties")
    driver.maximize_window()

    # Locate the button that becomes enabled after a delay
    button = driver.find_element(By.ID, "enableAfter")

    print("Button Text:", button.text)
    print("Button Located Successfully:", button.is_displayed())
    print("Button Enabled:", button.is_enabled())

    if button.is_displayed() and button.is_enabled():
        print("Verification: PASSED")
    else:
        print("Verification: FAILED")

finally:
    driver.quit()
    print("Browser session closed.")

