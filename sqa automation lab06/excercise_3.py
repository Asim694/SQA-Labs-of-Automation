
import unittest
from selenium import webdriver


class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def test_page_title(self):

        try:
            self.driver.get("https://www.google.com")

            assert "Google" in self.driver.title

            print("Test Passed: Google title verified.")

        except AssertionError:

            self.driver.save_screenshot(
                "failure_screenshot.png"
            )

            print("Test Failed: Screenshot saved.")

            raise

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()
