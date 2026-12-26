
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()

url = "https://demoqa.com/dynamic-properties"

try:
    driver.get(url)

    wait = WebDriverWait(driver, 10)

    enable_button = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )

    enable_button.click()
    print("Enable After 5 Seconds button clicked!")

    visible_button = wait.until(
        EC.visibility_of_element_located((By.ID, "visibleAfter"))
    )

    visible_button.click()
    print("Visible After 5 Seconds button clicked!")

    color_button = driver.find_element(By.ID, "colorChange")

    old_color = color_button.value_of_css_property("color")

    wait.until(
        lambda d: d.find_element(
            By.ID, "colorChange"
        ).value_of_css_property("color") != old_color
    )

    print("Color Change button color changed!")

    driver.implicitly_wait(10)

    driver.refresh()

    start_time = time.perf_counter()

    driver.find_element(By.ID, "visibleAfter")

    implicit_time = time.perf_counter() - start_time

    print("Implicit Wait Time:",
          round(implicit_time, 2), "seconds")

    driver.implicitly_wait(0)

    driver.refresh()

    start_time = time.perf_counter()

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located(
            (By.ID, "visibleAfter")
        )
    )

    explicit_time = time.perf_counter() - start_time

    print("Explicit Wait Time:",
          round(explicit_time, 2), "seconds")

    print("\n----- WAIT COMPARISON -----")

    print("Implicit Wait:",
          round(implicit_time, 2), "seconds")

    print("Explicit Wait:",
          round(explicit_time, 2), "seconds")

except Exception as e:
    print("Error:", e)

finally:
    driver.quit()
