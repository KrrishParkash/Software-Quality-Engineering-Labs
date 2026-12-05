
# Exercise 02: Explicit Wait

## Objective
To understand how explicit wait helps Selenium wait for specific conditions before interacting with web elements.

## Website
https://demoqa.com/dynamic-properties

## Selenium Concepts Used
- `WebDriverWait` – Waits for a specific condition.
- `EC.element_to_be_clickable()` – Waits until a button becomes clickable.
- `EC.visibility_of_element_located()` – Waits until an element becomes visible.
- `click()` – Clicks the enabled button.

## Procedure
1. Launch Chrome using Selenium WebDriver.
2. Open the DemoQA Dynamic Properties page.
3. Create an explicit wait with a maximum timeout of 15 seconds.
4. Wait until the dynamic button becomes clickable.
5. Click the button.
6. Wait until the color change element becomes visible.
7. Display the element details and verify the result.
8. Close the browser.

## Expected Result
The program should wait for the button to become clickable, click it, and locate the visible color change element.

## Conclusion
This exercise demonstrates how explicit wait allows Selenium to wait for specific conditions before performing actions on dynamic webpages.

