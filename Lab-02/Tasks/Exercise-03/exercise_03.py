
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Launch Chrome
driver = webdriver.Chrome()

try:
    # Open Wikipedia
    driver.get("https://www.wikipedia.org")
    time.sleep(3)

    print("Website:", driver.title)

    # Locate all anchor elements using TAG_NAME
    links = driver.find_elements(By.TAG_NAME, "a")

    # Display total number of links
    print("Total links found on Wikipedia:", len(links))

finally:
    # Close browser
    driver.quit()
    print("Browser session closed.")

