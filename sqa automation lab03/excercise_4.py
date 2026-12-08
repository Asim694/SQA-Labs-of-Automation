
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://the-internet.herokuapp.com/checkboxes")

checkbox = driver.find_element(By.XPATH, "(//input[@type='checkbox'])[1]")

initial_state = checkbox.is_selected()
print("Initial State:", initial_state)

checkbox.click()

new_state = checkbox.is_selected()
print("After First Click:", new_state)

checkbox.click()

final_state = checkbox.is_selected()
print("After Second Click:", final_state)

if initial_state == final_state:
    print("Success: Checkbox returned to original state.")
else:
    print("Checkbox state verification failed.")

driver.quit()
