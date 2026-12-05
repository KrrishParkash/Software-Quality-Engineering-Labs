
from selenium import webdriver
import time

print("EXERCISE 1: Full Page / Browser Screenshot")

driver = webdriver.Chrome()

try:
    # Open Wikipedia
    driver.get("https://www.wikipedia.org")
    driver.maximize_window()

    # Wait briefly for the page to load
    time.sleep(2)

    # Save browser screenshot
    driver.save_screenshot("wikipedia_screenshot.png")
    print("Screenshot saved.")

    # Capture screenshot as Base64 text
    screenshot_b64 = driver.get_screenshot_as_base64()
    print("Base64 Screenshot Captured:", bool(screenshot_b64))

    # Capture screenshot as PNG bytes
    screenshot_bytes = driver.get_screenshot_as_png()
    print("PNG Screenshot Captured:", bool(screenshot_bytes))

    print("Verification: PASSED")

finally:
    driver.quit()
    print("Browser session closed.")

