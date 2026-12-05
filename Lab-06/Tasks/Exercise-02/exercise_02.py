
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print("EXERCISE 2: Element Screenshot")

driver = webdriver.Chrome()

try:
    # Open Google
    driver.get("https://www.google.com")
    driver.maximize_window()

    time.sleep(2)

    # Locate Google's search box
    search_box = driver.find_element(By.NAME, "q")

    # Capture only the search box
    search_box.screenshot("google_search_box.png")

    print("Element Screenshot saved.")
    print("Element Located Successfully:", search_box.is_displayed())
    print("Verification: PASSED")

finally:
    driver.quit()
    print("Browser session closed.")

