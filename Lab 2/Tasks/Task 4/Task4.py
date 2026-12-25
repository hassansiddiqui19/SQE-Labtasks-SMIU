from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.w3schools.com/html/html_tables.asp")

cell = driver.find_element(
    By.XPATH, '//*[@id="customers"]/tbody/tr[4]/td[2]'
)

print("Located cell text:", cell.text)

driver.quit()