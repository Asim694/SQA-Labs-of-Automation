from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://demoqa.com/alerts")

    wait = WebDriverWait(driver, 10)

    confirm_btn = wait.until(EC.element_to_be_clickable((By.ID, "confirmButton")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", confirm_btn)
    driver.execute_script("arguments[0].click();", confirm_btn)

    confirm = wait.until(EC.alert_is_present())
    print("Confirm Message:", confirm.text)

    confirm.dismiss()

    driver.switch_to.default_content()

    result = wait.until(EC.visibility_of_element_located((By.ID, "confirmResult")))
    print("Page Result:", result.text)

finally:
    driver.quit()