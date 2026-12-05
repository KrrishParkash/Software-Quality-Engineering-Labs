# Exercise 06: Dropdown Selection

## Objective
To learn how to select options from a standard HTML dropdown using Selenium WebDriver.

## Website
https://the-internet.herokuapp.com/dropdown

## Selenium Concepts Used
- `find_element()` – Locates the dropdown.
- `Select()` – Creates a Selenium Select object.
- `select_by_visible_text()` – Selects an option using its displayed text.
- `select_by_index()` – Selects an option using its position.
- `select_by_value()` – Selects an option using its HTML value.
- `first_selected_option` – Gets the currently selected option.

## Procedure
1. Open the dropdown practice website.
2. Locate the dropdown element.
3. Select Option 1 using visible text.
4. Select Option 2 using index.
5. Select Option 1 using its value.
6. Display the selected option after each operation.
7. Verify the final selection and close the browser.

## Expected Result
The program should successfully select options using all three methods and display the selected option after each operation.

## Conclusion
This exercise demonstrates how Selenium uses the Select class to interact with standard HTML dropdown elements.
