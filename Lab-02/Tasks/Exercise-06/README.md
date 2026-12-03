# Exercise 06 – Locate a Table Cell Using XPath

## Objective
To locate a specific table cell using Selenium's XPath locator strategy.

## Website
https://www.w3schools.com/html/html_tables.asp

## Locator Strategy
`By.XPATH`

## XPath Expression
`(//table[@id='customers']//tr)[3]/td[2]`

## Selenium Method
`find_element()`

## Procedure
1. Launch Google Chrome.
2. Open the W3Schools HTML Tables page.
3. Locate the table with the ID `customers`.
4. Use XPath to select the third row and its second data cell.
5. Display the selected cell's text.
6. Close the browser.

## Expected Result
The program displays the text contained in the second `<td>` element of the third `<tr>` in the customers table.

## Conclusion
This exercise demonstrates how to use XPath expressions with Selenium to locate a specific cell inside an HTML table.
