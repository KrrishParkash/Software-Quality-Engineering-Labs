# Exercise 01: Simple Alert Handling

## Objective
To learn how to handle a simple JavaScript alert using Selenium WebDriver.

## Website
https://demoqa.com/alerts

## Selenium Concepts Used
- `find_element()` – Locates the alert button.
- `WebDriverWait()` – Waits for the alert to appear.
- `EC.alert_is_present()` – Checks whether an alert is available.
- `driver.switch_to.alert` – Switches to the alert.
- `alert.text` – Reads the alert message.
- `alert.accept()` – Accepts the alert by clicking OK.

## Procedure
1. Open the DemoQA Alerts page.
2. Click the simple alert button.
3. Wait for the JavaScript alert.
4. Read and display the alert message.
5. Accept the alert.
6. Close the browser.

## Expected Result
The program should display the alert message, accept the alert, and show a successful verification message.

## Conclusion
This exercise demonstrates how Selenium handles simple JavaScript alerts using the Alert interface.
