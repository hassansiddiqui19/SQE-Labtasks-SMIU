from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://demoqa.com/alerts")
driver.maximize_window()

name = "Hassan"

driver.find_element(By.ID, "promtButton").click()

alert = driver.switch_to.alert
print("Prompt Message:", alert.text)
alert.send_keys(name)
alert.accept()

result = driver.find_element(By.ID, "promptResult").text
print("Response:", result)

if name in result:
    print("Test Passed: Name verified successfully")
else:
    print("Test Failed")

driver.quit()