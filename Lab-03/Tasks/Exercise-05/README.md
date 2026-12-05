# Exercise 05: Radio Button Selection

## Objective
To learn how to select radio buttons and verify their selected state using Selenium WebDriver.

## Website
https://demoqa.com/automation-practice-form

## Selenium Concepts Used
- `find_element()` – Locates radio button labels and inputs.
- `click()` – Selects a radio button.
- `is_selected()` – Checks whether a radio button is selected.
- `execute_script()` – Clicks labels when the radio inputs are visually hidden.

## Procedure
1. Open the DemoQA practice form.
2. Locate the Male and Female radio button options.
3. Select Male and verify its state.
4. Select Female and verify its state.
5. Confirm that Male is no longer selected.
6. Close the browser.

## Expected Result
After selecting Female, Female should be selected and Male should not be selected.

## Conclusion
This exercise demonstrates how Selenium interacts with radio buttons and verifies that only one option in a radio group is selected at a time.
