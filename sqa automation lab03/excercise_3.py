from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://demoqa.com/automation-practice-form")
    wait = WebDriverWait(driver, 15)

    first_name = wait.until(EC.visibility_of_element_located((By.ID, "firstName")))
    first_name.send_keys("Ali")

    last_name = wait.until(EC.visibility_of_element_located((By.ID, "lastName")))
    last_name.send_keys("Khan")

    email = wait.until(EC.visibility_of_element_located((By.ID, "userEmail")))
    email.send_keys("ali@gmail.com")

    gender = wait.until(EC.element_to_be_clickable((By.XPATH, "//label[@for='gender-radio-1']")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", gender)
    gender.click()

    mobile = wait.until(EC.visibility_of_element_located((By.ID, "userNumber")))
    mobile.send_keys("3001234567")

    print("First Name:", first_name.get_attribute("value"))
    print("Last Name:", last_name.get_attribute("value"))
    print("Email:", email.get_attribute("value"))
    print("Mobile:", mobile.get_attribute("value"))
    print("Gender Selected:", gender.text)

finally:
    driver.quit()