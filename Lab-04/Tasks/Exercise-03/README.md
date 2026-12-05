# Exercise 03: Prompt Dialog Handling

## Objective
To learn how to enter text into a JavaScript prompt dialog and verify the response using Selenium WebDriver.

## Website
https://demoqa.com/alerts

## Selenium Concepts Used
- `find_element()` – Locates the prompt button.
- `WebDriverWait()` – Waits for the prompt dialog.
- `EC.alert_is_present()` – Checks whether the prompt appears.
- `driver.switch_to.alert` – Switches to the prompt dialog.
- `prompt.text` – Reads the prompt message.
- `prompt.send_keys()` – Enters text into the prompt.
- `prompt.accept()` – Accepts the prompt.
- `find_element()` – Locates the webpage response.

## Procedure
1. Open the DemoQA Alerts page.
2. Click the prompt button.
3. Wait for the prompt dialog.
4. Read and display the prompt message.
5. Enter the student's name.
6. Accept the prompt.
7. Read the response displayed on the webpage.
8. Verify that the entered name appears in the response.
9. Close the browser.

## Expected Result
The program should accept the entered name and display it in the webpage response.

## Conclusion
This exercise demonstrates how Selenium interacts with JavaScript prompt dialogs by entering text, accepting the prompt, and verifying the result.
