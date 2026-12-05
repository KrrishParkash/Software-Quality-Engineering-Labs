# Exercise 01: Implicit Wait

## Objective
To understand how implicit wait works in Selenium WebDriver when locating dynamic web elements.

## Website
https://demoqa.com/dynamic-properties

## Selenium Concepts Used
- `implicitly_wait(10)` – Sets a global wait of 10 seconds.
- `find_element()` – Locates the dynamic button.
- `is_displayed()` – Checks whether the button is visible.
- `is_enabled()` – Checks whether the button is enabled.

## Procedure
1. Launch Chrome using Selenium WebDriver.
2. Set an implicit wait of 10 seconds.
3. Open the DemoQA Dynamic Properties page.
4. Locate the button that becomes enabled after a delay.
5. Display the button text and its state.
6. Verify that the button is visible and enabled.
7. Close the browser.

## Expected Result
The program should locate the dynamic button and display its text, visibility, and enabled state.

## Conclusion
This exercise demonstrates how implicit wait allows Selenium to wait for elements while locating them on a dynamic webpage.
