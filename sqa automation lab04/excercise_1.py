from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://demoqa.com/alerts")

    wait = WebDriverWait(driver, 10)

    alert_btn = wait.until(EC.element_to_be_clickable((By.ID, "alertButton")))
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", alert_btn)
    driver.execute_script("arguments[0].click();", alert_btn)

    alert = wait.until(EC.alert_is_present())
    print("Alert Message:", alert.text)

    alert.accept()
    print("Alert Accepted Successfully")

finally:
    driver.quit()