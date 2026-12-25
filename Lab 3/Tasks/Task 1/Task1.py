
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://demoqa.com/automation-practice-form"

FIRST_NAME = "Hassan"
LAST_NAME = "Siddiqui"
EMAIL = "hassan.Sidd@gmail.com"
GENDER_LABEL = "Male"      
MOBILE = "3001234567"       


def main():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 15)

    try:
        driver.maximize_window()
        driver.get(URL)

        first_name = wait.until(
            EC.visibility_of_element_located((By.ID, "firstName"))
        )
        last_name = driver.find_element(By.ID, "lastName")
        email = driver.find_element(By.ID, "userEmail")
        mobile = driver.find_element(By.ID, "userNumber")

        first_name.send_keys(FIRST_NAME)
        last_name.send_keys(LAST_NAME)
        email.send_keys(EMAIL)
        gender_label = driver.find_element(
            By.XPATH, f"//label[normalize-space()='{GENDER_LABEL}']"
        )
        driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});", gender_label
        )
        gender_label.click()

        mobile.send_keys(MOBILE)

        assert first_name.get_attribute("value") == FIRST_NAME
        assert last_name.get_attribute("value") == LAST_NAME
        assert email.get_attribute("value") == EMAIL
        assert mobile.get_attribute("value") == MOBILE

        gender_input = driver.find_element(
            By.ID, {
                "Male": "gender-radio-1",
                "Female": "gender-radio-2",
                "Other": "gender-radio-3"
            }[GENDER_LABEL]
        )
        assert gender_input.is_selected()

        print("EXERCISE 3: PASSED")
        print("First name verified:", first_name.get_attribute("value"))
        print("Last name verified:", last_name.get_attribute("value"))
        print("Email verified:", email.get_attribute("value"))
        print("Gender selected:", GENDER_LABEL)
        print("Mobile verified:", mobile.get_attribute("value"))

    finally:
        driver.quit()


if __name__ == "__main__":
    main()
