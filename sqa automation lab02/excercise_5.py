
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.selenium.dev/selenium/web/web-form.html")

text_inputs = driver.find_elements(
    By.CSS_SELECTOR, "input[type='text']"
)
print("Total Text Inputs:", len(text_inputs))

for item in text_inputs:
    print("ID:", item.get_attribute("id"))
    print("Name:", item.get_attribute("name"))

driver.quit()
