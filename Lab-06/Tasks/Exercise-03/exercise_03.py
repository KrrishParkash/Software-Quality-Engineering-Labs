
import unittest
from selenium import webdriver


class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()

    def test_page_title(self):
        try:
            # Open Google
            self.driver.get("https://www.google.com")

            # Verify the page title
            assert "Google" in self.driver.title

            print("Page Title:", self.driver.title)
            print("Verification: PASSED")

        except AssertionError:
            # Capture screenshot if the assertion fails
            self.driver.save_screenshot("failure_screenshot.png")
            print("Failure screenshot saved.")
            raise

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main()

