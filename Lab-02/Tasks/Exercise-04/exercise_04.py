
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Launch Chrome browser
driver = webdriver.Chrome()

try:
    # Open SauceDemo login page
    driver.get("https://www.saucedemo.com/")
    time.sleep(3)

    print("Website:", driver.title)

    # Locate username field using ID
    username_id = driver.find_element(By.ID, "user-name")
    print("Username field found using ID locator.")

    # Locate username field using NAME
    username_name = driver.find_element(By.NAME, "user-name")
    print("Username field found using NAME locator.")

    # Locate username field using CLASS_NAME
    username_class = driver.find_element(By.CLASS_NAME, "form_input")
    print("Username field found using CLASS_NAME locator.")

finally:
    # Close browser
    driver.quit()
    print("Browser session closed.")

