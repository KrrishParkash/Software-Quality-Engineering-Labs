# Exercise 03 – Count Links on Wikipedia

## Objective
To locate all anchor (`<a>`) elements on Wikipedia using Selenium's By.TAG_NAME locator and count the total number of links.

## Steps Performed
1. Open Google Chrome using Selenium WebDriver.
2. Navigate to https://www.wikipedia.org.
3. Locate all anchor elements using `By.TAG_NAME`.
4. Count the matching elements using `len()`.
5. Display the total number of links.
6. Close the browser using `driver.quit()`.

## Locator Used
`By.TAG_NAME`

## Python Method
`find_elements()`

## Expected Result
The program displays the Wikipedia page title, total number of links found, and browser closing confirmation.

**Note:** The link count may change when Wikipedia updates its homepage.
