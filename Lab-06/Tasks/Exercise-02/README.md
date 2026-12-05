
# Exercise 02: Element Screenshot

## Objective
To capture a screenshot of a specific webpage element using Selenium WebDriver.

## Website
https://www.google.com

## Selenium Concepts Used
- `find_element()` – Locates a specific webpage element.
- `By.NAME` – Finds the Google search box using its name attribute.
- `screenshot()` – Captures only the selected element as an image.
- `is_displayed()` – Checks whether the element is visible.

## Procedure
1. Launch Google Chrome using Selenium WebDriver.
2. Open the Google website.
3. Wait briefly for the page to load.
4. Locate the Google search box using its name attribute.
5. Capture a screenshot of only the search box.
6. Verify that the element is visible.
7. Close the browser.

## Expected Result
The program should locate Google's search box and save its screenshot as `google_search_box.png`.

## Conclusion
This exercise demonstrates how Selenium WebDriver can capture screenshots of individual webpage elements instead of the entire browser window.

