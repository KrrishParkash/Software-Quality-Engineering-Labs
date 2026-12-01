
from selenium import webdriver
import time

driver = webdriver.Chrome()

# Open website
driver.get("https://www.python.org")
time.sleep(2)

# Store title before refresh
title_before = driver.title
print("Title before refresh:", title_before)

# Refresh page
driver.refresh()
time.sleep(2)

# Store title after refresh
title_after = driver.title
print("Title after refresh:", title_after)

# Compare titles
if title_before == title_after:
    print("Title remained the same: True")
else:
    print("Title remained the same: False")

# Close browser
driver.quit()
print("Browser session closed.")
