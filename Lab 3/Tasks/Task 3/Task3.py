

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://demoqa.com/automation-practice-form"


def main():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 15)

    try:
        driver.maximize_window()
        driver.get(URL)

        male = wait.until(
            EC.presence_of_element_located((By.ID, "gender-radio-1"))
        )
        female = driver.find_element(By.ID, "gender-radio-2")

        male_label = driver.find_element(
            By.XPATH, "//label[@for='gender-radio-1']"
        )
        female_label = driver.find_element(
            By.XPATH, "//label[@for='gender-radio-2']"
        )

        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", male_label
        )
        male_label.click()

        print("After selecting Male:")
        print("Male selected:", male.is_selected())
        print("Female selected:", female.is_selected())
        assert male.is_selected()
        assert not female.is_selected()

        female_label.click()

        print("After selecting Female:")
        print("Male selected:", male.is_selected())
        print("Female selected:", female.is_selected())
        assert not male.is_selected()
        assert female.is_selected()

        print("EXERCISE 5: PASSED")
        print("Only one radio option in the group is selected at a time.")

    finally:
        driver.quit()


if __name__ == "__main__":
    main()
