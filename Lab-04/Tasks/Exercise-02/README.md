# Exercise 02: Confirm Dialog Handling

## Objective
To learn how to handle JavaScript confirmation dialogs using Selenium WebDriver.

## Website
https://demoqa.com/alerts

## Selenium Concepts Used
- `find_element()` – Locates the confirmation button.
- `WebDriverWait()` – Waits for the dialog.
- `EC.alert_is_present()` – Checks whether the dialog appears.
- `driver.switch_to.alert` – Switches to the confirmation dialog.
- `confirm.text` – Reads the dialog message.
- `confirm.dismiss()` – Clicks Cancel.
- `find_element()` – Locates the result displayed on the webpage.

## Procedure
1. Open the DemoQA Alerts page.
2. Click the confirmation button.
3. Wait for the confirmation dialog.
4. Read and display its message.
5. Dismiss the dialog by clicking Cancel.
6. Read the result displayed on the webpage.
7. Verify that the result confirms cancellation.
8. Close the browser.

## Expected Result
The confirmation dialog should be dismissed, and the webpage should display a cancellation message.

## Conclusion
This exercise demonstrates how Selenium handles confirmation dialogs using the accept and dismiss operations.
