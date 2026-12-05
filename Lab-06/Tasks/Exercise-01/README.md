
# Exercise 01: Full Page / Browser Screenshot

## Objective
To capture a browser screenshot using Selenium WebDriver and understand different screenshot methods.

## Website
https://www.wikipedia.org

## Selenium Concepts Used
- `save_screenshot()` – Saves the browser screenshot as an image file.
- `get_screenshot_as_base64()` – Returns screenshot data as Base64 text.
- `get_screenshot_as_png()` – Returns screenshot data as PNG bytes.
- `time.sleep(2)` – Waits briefly for the webpage to load.

## Procedure
1. Launch Google Chrome using Selenium WebDriver.
2. Open the Wikipedia website.
3. Maximize the browser window.
4. Wait for two seconds.
5. Capture and save the browser screenshot.
6. Capture screenshot data as Base64 text.
7. Capture screenshot data as PNG bytes.
8. Close the browser.

## Expected Result
The program should save `wikipedia_screenshot.png` and successfully capture screenshot data using the Base64 and PNG methods.

## Conclusion
This exercise demonstrates how Selenium WebDriver captures browser screenshots and returns screenshot data in different formats.

