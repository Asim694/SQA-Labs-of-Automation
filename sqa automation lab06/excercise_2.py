
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

try:
    driver.get("https://www.google.com")

    driver.maximize_window()

    logo = driver.find_element(By.ID, "hplogo")

    logo.screenshot("google_logo.png")

    print("Google logo screenshot saved successfully!")

finally:
    driver.quit()
