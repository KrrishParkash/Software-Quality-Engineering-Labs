
from selenium import webdriver
import time

driver = webdriver.Chrome()

# Maximize browser window
driver.maximize_window()

# Open first website
driver.get("https://www.google.com")
time.sleep(2)

print("First title:", driver.title)
print("First URL:", driver.current_url)

# Open second website
driver.get("https://www.wikipedia.org")
time.sleep(2)

print("Second title:", driver.title)
print("Second URL:", driver.current_url)

# Go back
driver.back()
time.sleep(2)
print("After Back:", driver.title)

# Go forward
driver.forward()
time.sleep(2)
print("After Forward:", driver.title)

# Refresh page
driver.refresh()
time.sleep(2)
print("After Refresh:", driver.title)

# Close browser
driver.quit()
print("Browser session closed.")
