# Exercise 04: Password Confirmation Validation

## Objective
To test password confirmation validation by entering two different passwords and checking whether the form displays an error message.

## Testing Environment
Local HTML registration form created using Python.

## Selenium Concepts Used
- `find_element()` – Locates password fields and the Register button.
- `send_keys()` – Enters passwords.
- `click()` – Submits the form.
- `text` – Reads the validation message.
- `Path` – Creates and opens the local HTML form.

## Procedure
1. Launch Chrome using Selenium WebDriver.
2. Create and open the local registration form.
3. Enter a password.
4. Enter a different confirmation password.
5. Click the Register button.
6. Read the validation message.
7. Verify that the mismatch message appears.
8. Close the browser.

## Test Data
- Password: `Password123`
- Confirm Password: `Different123`

## Expected Result
The form should display the message "Passwords do not match" when the two passwords are different.

## Conclusion
This exercise demonstrates how Selenium can test password confirmation and detect mismatched passwords.
