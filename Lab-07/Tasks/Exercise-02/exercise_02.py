
from selenium import webdriver
from selenium.webdriver.common.by import By

print("EXERCISE 2: Email Format Validation")

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/automation-practice-form")
    driver.maximize_window()

    email_field = driver.find_element(By.ID, "userEmail")

    invalid_emails = [
        "notanemail",
        "missing@",
        "@nodomain.com",
        "user@.com"
    ]

    for email in invalid_emails:
        email_field.clear()
        email_field.send_keys(email)

        is_valid = driver.execute_script(
            "return arguments[0].checkValidity();",
            email_field
        )

        message = driver.execute_script(
            "return arguments[0].validationMessage;",
            email_field
        )

        print("\nEmail:", email)
        print("Valid:", is_valid)
        print("Validation Message:", message)

    # Test a valid-format email
    email_field.clear()
    email_field.send_keys("test@example.com")

    valid_email = email_field.get_attribute("value")
    valid_state = driver.execute_script(
        "return arguments[0].checkValidity();",
        email_field
    )

    print("\nValid Email:", valid_email)
    print("Valid Email Accepted:", valid_state)

    if not valid_state:
        print("Verification: FAILED")
    else:
        print("Verification: PASSED")

finally:
    driver.quit()
    print("Browser session closed.")

