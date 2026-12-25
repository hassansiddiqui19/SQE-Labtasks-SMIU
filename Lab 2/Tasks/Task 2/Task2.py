from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://netflix.com/login")

username1 = driver.find_element(By.ID, "username")
print("Username found using ID")

username2 = driver.find_element(By.NAME, "username")
print("Username found using Name")

username3 = driver.find_element(By.CSS_SELECTOR, "#username")
print("Username found using CSS Selector")

driver.quit()