
from selenium import webdriver
from selenium.webdriver.common.by import By
from pathlib import Path

print("EXERCISE 4: Password Confirmation Validation")

driver = webdriver.Chrome()

try:
    # Create a local HTML form for testing
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Password Confirmation Test</title>
    </head>
    <body>
        <h2>Registration Form</h2>

        <form id="registrationForm">
            <label>Password:</label>
            <input type="password" id="password" required>

            <br><br>

            <label>Confirm Password:</label>
            <input type="password" id="confirmPassword" required>

            <br><br>

            <button type="submit">Register</button>

            <p id="message"></p>
        </form>

        <script>
            document.getElementById("registrationForm")
                .addEventListener("submit", function(event) {
                    event.preventDefault();

                    const password =
                        document.getElementById("password").value;

                    const confirmPassword =
                        document.getElementById("confirmPassword").value;

                    const message =
                        document.getElementById("message");

                    if (password !== confirmPassword) {
                        message.textContent = "Passwords do not match";
                    } else {
                        message.textContent = "Passwords match";
                    }
                });
        </script>
    </body>
    </html>
    """

    # Save and open the local HTML page
    html_path = Path(__file__).with_name("password_form.html")
    html_path.write_text(html, encoding="utf-8")

    driver.get(html_path.resolve().as_uri())
    driver.maximize_window()

    # Enter mismatched passwords
    password_field = driver.find_element(By.ID, "password")
    confirm_field = driver.find_element(By.ID, "confirmPassword")

    password_field.send_keys("Password123")
    confirm_field.send_keys("Different123")

    # Submit the form
    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    # Read the validation message
    message = driver.find_element(By.ID, "message").text

    print("Password Entered: Password123")
    print("Confirm Password Entered: Different123")
    print("Validation Message:", message)

    if message == "Passwords do not match":
        print("Verification: PASSED")
    else:
        print("Verification: FAILED")

finally:
    driver.quit()
    print("Browser session closed.")

