
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

driver.get("https://www.w3schools.com/html/html_tables.asp")

xpath_expression = "//table[@id='customers']//tr[3]/td[2]"

cell = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.XPATH, xpath_expression))
)

print("Located Cell Text:", cell.text)

driver.quit()
