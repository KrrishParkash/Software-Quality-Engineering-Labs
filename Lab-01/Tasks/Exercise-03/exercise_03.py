
from selenium import webdriver
import time

driver = webdriver.Chrome()

urls = [
    "https://www.google.com",
    "https://www.wikipedia.org",
    "https://www.python.org"
]

# Open three websites
for url in urls:
    driver.get(url)
    time.sleep(2)

    print("Title:", driver.title)
    print("URL:", driver.current_url)
    print("-" * 40)

# Go back twice
driver.back()
time.sleep(2)
print("After first back:", driver.title)

driver.back()
time.sleep(2)
print("After second back:", driver.title)

# Go forward once
driver.forward()
time.sleep(2)
print("After forward:", driver.title)

# Close browser
driver.quit()
print("Browser session closed.")
