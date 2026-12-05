
# Exercise 01: Required Field Validation

## Objective
To test required field validation by submitting a web form without entering any information.

## Website
https://demoqa.com/automation-practice-form

## Selenium Concepts Used
- `find_element()` – Locates form elements.
- `click()` – Attempts to submit the form.
- `value_of_css_property()` – Reads the CSS border color of the first-name field.
- `WebDriverWait` – Waits for the submit button to become clickable.
- `scrollIntoView()` – Scrolls the page to the submit button.

## Procedure
1. Launch Chrome using Selenium WebDriver.
2. Open the DemoQA practice form.
3. Leave all required fields empty.
4. Locate and click the Submit button.
5. Inspect the first-name field's border color.
6. Display the validation information.
7. Close the browser.

## Expected Result
The form should prevent submission when required fields are empty. Selenium should read the first-name field's CSS border color.

## Conclusion
This exercise demonstrates how Selenium can test required form fields and inspect their visual validation styling.

