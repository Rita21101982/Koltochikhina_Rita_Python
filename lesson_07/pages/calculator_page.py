from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CalculatorPage:

    DELAY_INPUT = (By.ID, "delay")
    NUMBER_7 = (By.XPATH, "//span[normalize-space()='7']")
    SIGN_PLUS = (By.XPATH, "//span[normalize-space()='+']")
    NUMBER_8 = (By.XPATH, "//span[normalize-space()='8']")
    SIGN_EQUALS = (By.XPATH, "//span[@class='btn btn-outline-warning']")
    RESULT = (By.XPATH, "//div[@class='screen']")

    def __init__(self, driver, url):
        self.driver = driver
        self.url = url
        self.wait = WebDriverWait(self.driver, 60)
        self.wait_45 = WebDriverWait(self.driver, 45)

    def open_calc(self):
        self.driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html")

    def enter_delay(self, delay_seconds):
        self.wait.until(
            EC.presence_of_element_located(self.DELAY_INPUT)).clear()
        self.driver.find_element(*self.DELAY_INPUT).send_keys(delay_seconds)

    def click_number7(self):
        self.driver.find_element(*self.NUMBER_7).click()

    def click_operator(self):
        self.driver.find_element(*self.SIGN_PLUS).click()

    def click_number8(self):
        self.driver.find_element(*self.NUMBER_8).click()

    def click_equals(self):
        self.driver.find_element(*self.SIGN_EQUALS).click()

    def get_result(self):
        self.wait_45.until(EC.text_to_be_present_in_element(self.RESULT, "15"))
        result_element = self.driver.find_element(*self.RESULT)
        return result_element.text.strip()
