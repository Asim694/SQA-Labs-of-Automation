from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://demoqa.com/automation-practice-form")

    wait = WebDriverWait(driver, 15)

    submit_btn = wait.until(
        EC.presence_of_element_located((By.ID, "submit"))
    )

    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        submit_btn
    )

    driver.execute_script(
        "arguments[0].click();",
        submit_btn
    )

    print("Submit button clicked successfully.")

    first_name = driver.find_element(By.ID, "firstName")

    border_color = first_name.value_of_css_property("border-color")

    print("First Name Border Color:", border_color)

    is_valid = driver.execute_script(
        "return arguments[0].validity.valid;",
        first_name
    )

    print("First Name Valid:", is_valid)

finally:
    driver.quit()
