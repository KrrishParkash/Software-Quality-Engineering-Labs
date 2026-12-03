# Exercise 05 – Locate Text Input Fields Using CSS Selector

## Objective
To locate all text input fields on a webpage using Selenium's CSS_SELECTOR locator strategy.

## Website
https://www.w3schools.com/html/html_forms.asp

## Locator Strategy
`By.CSS_SELECTOR`

## CSS Selector Used
`input[type='text']`

## Selenium Method
`find_elements()`

## Procedure
1. Launch Google Chrome.
2. Open the W3Schools HTML Forms page.
3. Locate all input elements having type="text".
4. Count the matching input fields.
5. Display the ID, name, and type attributes of each field.
6. Close the browser.

## Expected Result
The program displays the total number of matching text input fields and their identifying attributes.

**Note:** The number of matching fields may change if the webpage is updated.

## Conclusion
This exercise demonstrates how to use CSS selectors with Selenium to locate multiple text input fields on a webpage.
