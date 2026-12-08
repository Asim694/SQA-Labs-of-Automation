
from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://www.google.com")

driver.get("https://www.wikipedia.org")

driver.get("https://www.youtube.com")

driver.back()
driver.back()

print("After Back Operations:")
print("Current Page Title:", driver.title)

driver.forward()

print("\nAfter Forward Operation:")
print("Current Page Title:", driver.title)


driver.quit()
