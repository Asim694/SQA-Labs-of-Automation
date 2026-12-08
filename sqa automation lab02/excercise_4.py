
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/login")

username1 = driver.find_element(By.ID, "username")
print("Username field found using ID")

username2 = driver.find_element(By.NAME, "username")
print("Username field found using NAME")

username3 = driver.find_element(By.CSS_SELECTOR, "input#username")
print("Username field found using CSS SELECTOR")

driver.quit()
