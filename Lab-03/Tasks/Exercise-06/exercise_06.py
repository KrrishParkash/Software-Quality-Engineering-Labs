
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

print("EXERCISE 6: Dropdown Selection")

driver = webdriver.Chrome()

try:
    driver.get("https://the-internet.herokuapp.com/dropdown")
    driver.maximize_window()

    # Locate the standard HTML dropdown
    dropdown_element = driver.find_element(By.ID, "dropdown")
    dropdown = Select(dropdown_element)

    # Select by visible text
    dropdown.select_by_visible_text("Option 1")
    print("Selected by Visible Text:", dropdown.first_selected_option.text)

    # Select by index
    dropdown.select_by_index(2)
    print("Selected by Index:", dropdown.first_selected_option.text)

    # Select by value
    dropdown.select_by_value("1")
    print("Selected by Value:", dropdown.first_selected_option.text)

    # Verify final selection
    if dropdown.first_selected_option.text == "Option 1":
        print("Verification: PASSED")
    else:
        print("Verification: FAILED")

finally:
    driver.quit()
    print("Browser session closed.")

