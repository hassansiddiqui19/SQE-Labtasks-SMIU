
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), "screenshots")
os.makedirs(folder, exist_ok=True)

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

try:
    websites = {
        "google": "https://www.google.com",
        "python": "https://www.python.org",
        "bianime": "https://bianime.bz"
    }

    for name, url in websites.items():

        driver.get(url)

        wait.until(
            lambda d: d.execute_script(
                "return document.readyState"
            ) == "complete"
        )

        path = os.path.join(folder, name + ".png")
        driver.save_screenshot(path)

        print(name, "screenshot saved successfully!")

    driver.get("https://www.python.org")

    header = wait.until(
        EC.visibility_of_element_located(
            (By.CSS_SELECTOR, "header")
        )
    )

    header_path = os.path.join(folder, "header.png")
    header.screenshot(header_path)

    print("Header screenshot saved successfully!")

finally:
    driver.quit()
