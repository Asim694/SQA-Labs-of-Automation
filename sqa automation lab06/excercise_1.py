
import time
from selenium import webdriver

driver = webdriver.Chrome()

try:
    driver.get("https://www.wikipedia.org")
    driver.maximize_window()
    time.sleep(2)

    driver.save_screenshot("wikipedia_screenshot.png")
    print("Screenshot saved successfully!")

    screenshot_b64 = driver.get_screenshot_as_base64()
    print("Base64 Characters:", len(screenshot_b64))

    screenshot_bytes = driver.get_screenshot_as_png()
    print("PNG Bytes:", len(screenshot_bytes))

finally:
    driver.quit()