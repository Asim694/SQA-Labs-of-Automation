
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

driver = webdriver.Chrome()

driver.get("https://www.google.com")
print("Website 1")
print("Title:", driver.title)
print("URL:", driver.current_url)

driver.get("https://www.wikipedia.org")
print("\nWebsite 2")
print("Title:", driver.title)
print("URL:", driver.current_url)

driver.get("https://www.youtube.com")
print("\nWebsite 3")
print("Title:", driver.title)
print("URL:", driver.current_url)

driver.back()
driver.back()

print("\nAfter going back twice:")
print("Current Title:", driver.title)

driver.forward()

print("\nAfter going forward once:")
print("Current Title:", driver.title)


driver.quit()
