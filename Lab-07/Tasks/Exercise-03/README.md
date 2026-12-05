# Exercise 03: Phone Number Validation

## Objective
To test how a web form handles alphabetical characters entered into a phone number field using Selenium WebDriver.

## Website
https://demoqa.com/automation-practice-form

## Selenium Concepts Used
- `find_element()` – Locates the phone number field.
- `send_keys()` – Enters test characters.
- `get_attribute()` – Reads the field value and maximum length.
- `isalpha()` – Checks whether alphabetical characters are present.

## Procedure
1. Launch Chrome using Selenium WebDriver.
2. Open the DemoQA practice form.
3. Locate the phone number field.
4. Enter a combination of letters and numbers.
5. Read the actual field value.
6. Check whether alphabetical characters were accepted.
7. Display the verification result.
8. Close the browser.

## Test Input
`abc123xyz`

## Expected Result
The test checks whether the phone number field accepts alphabetical characters. The actual result depends on the website's input validation.

## Conclusion
This exercise demonstrates how Selenium can test phone number fields and identify whether invalid alphabetical characters are accepted.
