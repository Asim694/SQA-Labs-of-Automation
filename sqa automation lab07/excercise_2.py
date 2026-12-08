
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get("https://demoqa.com/automation-practice-form")

    wait = WebDriverWait(driver, 15)

    email_field = wait.until(
        EC.presence_of_element_located((By.ID, "userEmail"))
    )

    invalid_emails = [
        "notanemail",
        "missing@",
        "@nodomain.com",
        "user@.com"
    ]

    print("----- INVALID EMAIL TESTING -----")

    for email in invalid_emails:

        email_field.clear()
        email_field.send_keys(email)

        is_valid = driver.execute_script(
            "return arguments[0].validity.valid;",
            email_field
        )

        print("Email:", email)
        print("Is Valid:", is_valid)
        print("-------------------------")
    print("----- VALID EMAIL TESTING -----")

    email_field.clear()
    email_field.send_keys("test@example.com")

    is_valid = driver.execute_script(
        "return arguments[0].validity.valid;",
        email_field
    )

    print("Email: test@example.com")
    print("Is Valid:", is_valid)

finally:
    driver.quit()
