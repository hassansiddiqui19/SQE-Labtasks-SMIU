
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://demoqa.com/automation-practice-form"
CHECKBOX_ID = "hobbies-checkbox-1"  # Sports checkbox


def main():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 15)

    try:
        driver.maximize_window()
        driver.get(URL)

        checkbox = wait.until(
            EC.presence_of_element_located((By.ID, CHECKBOX_ID))
        )
        label = driver.find_element(
            By.XPATH, f"//label[@for='{CHECKBOX_ID}']"
        )

        initial_state = checkbox.is_selected()
        print("Initial checkbox state:", initial_state)

        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", label
        )
        label.click()

        after_first_click = checkbox.is_selected()
        print("State after first click:", after_first_click)
        assert after_first_click != initial_state, (
            "The checkbox state did not change after the first click."
        )

        label.click()

        after_second_click = checkbox.is_selected()
        print("State after second click:", after_second_click)
        assert after_second_click == initial_state, (
            "The checkbox did not return to its initial state."
        )

        print("EXERCISE 4: PASSED")

    finally:
        driver.quit()


if __name__ == "__main__":
    main()
