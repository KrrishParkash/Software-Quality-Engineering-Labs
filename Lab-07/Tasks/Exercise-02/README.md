# Exercise 02: Email Format Validation

## Objective
To test email format validation using Selenium WebDriver and browser validation features.

## Website
https://demoqa.com/automation-practice-form

## Selenium Concepts Used
- `find_element()` – Locates the email field.
- `send_keys()` – Enters email addresses.
- `clear()` – Clears the previous email.
- `checkValidity()` – Checks whether the email format is valid.
- `validationMessage` – Reads the browser's validation message.

## Procedure
1. Launch Chrome using Selenium WebDriver.
2. Open the DemoQA practice form.
3. Locate the email field.
4. Enter different invalid email formats.
5. Check the browser's validation state and message.
6. Enter a valid-format email.
7. Verify whether the valid-format email is accepted.
8. Close the browser.

## Test Email Addresses
- notanemail
- missing@
- @nodomain.com
- user@.com
- test@example.com

## Expected Result
Invalid email formats should fail browser validation, while a valid-format email should pass.

## Conclusion
This exercise demonstrates how Selenium can test email input validation using browser validation features.
