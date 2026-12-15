from selenium.webdriver.chrome.webdriver import WebDriver
from pages.calculator_page import CalculatorPage


def test_calculator(driver: WebDriver):
        page = CalculatorPage(driver,
                "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")

        page.open_calc()
        page.enter_delay()
        page.click_number7()
        page.click_operator()
        page.click_number8()
        page.get_result()

        assert page.get_result() == "15"
