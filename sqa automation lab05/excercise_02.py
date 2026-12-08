
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://demoqa.com/dynamic-properties")

    wait = WebDriverWait(driver, 15)

    btn = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        btn
    )

    btn = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    btn.click()

    print("Button clicked successfully!")

    elem = wait.until(
        EC.visibility_of_element_located((By.ID, "colorChange"))
    )

    print("Color Change Element Visible:", elem.text)

finally:
    driver.quit()
    print("Browser closed successfully.")
