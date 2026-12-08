
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")

    driver.find_element(By.ID, "promtButton").click()

    WebDriverWait(driver, 10).until(EC.alert_is_present())

    prompt = driver.switch_to.alert

    print("Prompt Message:", prompt.text)

    name = "Hassan Raza"
    prompt.send_keys(name)

    prompt.accept()

    result = driver.find_element(By.ID, "promptResult")

    print("Prompt Response:", result.text)

    if name in result.text:
        print("Success: Name verified!")
    else:
        print("Name verification failed!")

finally:
    driver.quit()
