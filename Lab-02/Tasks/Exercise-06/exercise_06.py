

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Launch Chrome browser
driver = webdriver.Chrome()

try:
    # Open W3Schools HTML Tables page
    driver.get("https://www.w3schools.com/html/html_tables.asp")
    time.sleep(3)

    print("Website:", driver.title)

    # Locate the second TD inside the third TR
    cell = driver.find_element(
        By.XPATH,
        "(//table[@id='customers']//tr)[3]/td[2]"
    )

    # Display the cell text
    print("Text found in the selected table cell:", cell.text)

finally:
    # Close browser
    driver.quit()
    print("Browser session closed.")
