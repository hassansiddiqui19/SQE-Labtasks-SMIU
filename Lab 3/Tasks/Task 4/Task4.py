
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

URL = "https://the-internet.herokuapp.com/dropdown"


def print_selected_option(dropdown, method_name):
    selected = dropdown.first_selected_option
    print(
        f"After {method_name}: "
        f"text='{selected.text}', value='{selected.get_attribute('value')}'"
    )


def main():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 15)

    try:
        driver.maximize_window()
        driver.get(URL)

        dropdown_element = wait.until(
            EC.presence_of_element_located((By.ID, "dropdown"))
        )
        dropdown = Select(dropdown_element)

        # Select by the text visible to the user.
        dropdown.select_by_visible_text("Option 1")
        print_selected_option(dropdown, "select_by_visible_text")

        # Select by the option's zero-based index in the dropdown.
        # Index 0 is the placeholder; index 2 is Option 2.
        dropdown.select_by_index(2)
        print_selected_option(dropdown, "select_by_index")

        # Select by the HTML value attribute.
        dropdown.select_by_value("1")
        print_selected_option(dropdown, "select_by_value")

        print("EXERCISE 6: PASSED")

    finally:
        driver.quit()


if __name__ == "__main__":
    main()
