import pytest
from selenium import webdriver
from selenium.webdriver.chrome.webdriver import WebDriver
from pages.calculator_page import CalculatorPage


@pytest.fixture
def driver():
        driver = webdriver.Chrome()
        driver.maximize_window()
        yield driver
        driver.quit()


def test_calculator(driver: WebDriver):
        page = CalculatorPage(driver,
                "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")

        page.open_calc()
        page.enter_delay(45)
        page.click_number7()
        page.click_operator()
        page.click_number8()
        page.click_equals()
        page.get_result()

        assert page.get_result() == "15"
