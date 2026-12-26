import pytest
from selenium import webdriver


@pytest.fixture
def driver():

    browser = webdriver.Chrome()

    yield browser

    browser.quit()


def test_website_title(driver):

    driver.get("https://www.python.org")

    # Check website title
    assert "Python" in driver.title