
# Exercise 03: Screenshot on Test Failure

## Objective
To capture a screenshot automatically when an automated test fails using Python's unittest framework and Selenium WebDriver.

## Website
https://www.google.com

## Python and Selenium Concepts Used
- `unittest` – Python testing framework.
- `setUp()` – Starts the browser before the test.
- `test_page_title()` – Checks the Google page title.
- `assert` – Verifies the expected page title.
- `save_screenshot()` – Captures a screenshot if the assertion fails.
- `tearDown()` – Closes the browser after the test.

## Procedure
1. Create a test class using unittest.
2. Launch Chrome in the setUp method.
3. Open Google.
4. Check whether the page title contains "Google".
5. If the assertion fails, capture a failure screenshot.
6. Re-raise the assertion failure.
7. Close the browser using tearDown.

## Expected Result
The test should pass when the Google page title contains "Google". If the assertion fails, the program should save `failure_screenshot.png` before reporting the failure.

## Conclusion
This exercise demonstrates how Selenium WebDriver can capture visual evidence automatically when an automated test fails.

