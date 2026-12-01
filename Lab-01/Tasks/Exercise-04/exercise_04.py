
from selenium import webdriver
import time

driver = webdriver.Chrome()

pages = [
    "https://www.google.com",
    "https://www.wikipedia.org",
    "https://www.python.org"
]

# Open three websites
for page in pages:
    driver.get(page)
    time.sleep(2)
    print("Opened:", driver.title)

# Go back twice
driver.back()
time.sleep(2)

driver.back()
time.sleep(2)

print("Title after two Back operations:", driver.title)

# Go forward once
driver.forward()
time.sleep(2)

print("Title after one Forward operation:", driver.title)

# Close browser
driver.quit()
print("Browser session closed.")

