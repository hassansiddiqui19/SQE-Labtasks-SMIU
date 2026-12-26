from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://demoqa.com/alerts")
driver.maximize_window()

driver.find_element(By.ID, "confirmButton").click()

alert = driver.switch_to.alert
print("Alert Message:", alert.text)
alert.accept()

accept_result = driver.find_element(By.ID, "confirmResult").text
print("Accept Result:", accept_result)

driver.find_element(By.ID, "confirmButton").click()

alert = driver.switch_to.alert
print("Alert Message:", alert.text)
alert.dismiss()

dismiss_result = driver.find_element(By.ID, "confirmResult").text
print("Dismiss Result:", dismiss_result)

driver.quit()