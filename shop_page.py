from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


class ShopPage:

    LOGIN = (By.CSS_SELECTOR, "#user-name")
    PASSWORD = (By.CSS_SELECTOR, "#password")
    LOGIN_BTN = (By.CSS_SELECTOR, "#login-button")
    SAUCE_LABS_BACKPACK = (By.CSS_SELECTOR, "#add-to-cart-sauce-labs-backpack")
    SAUCE_LABS_BOLT_T_SHIRT = (By.CSS_SELECTOR, "#add-to-cart-sauce-labs-bolt-t-shirt")
    SAUCE_LABS_ONESIE = (By.CSS_SELECTOR, "#add-to-cart-sauce-labs-onesie")
    BASKET = (By.CSS_SELECTOR, "a[aria-label='Cart, 3 items']")
    CHECKOUT_BTN = (By.ID, "checkout")
    FIRSTNAME = (By.ID, "first-name")
    LASTNAME = (By.ID, "last-name")
    INDEX = (By.ID, "postal-code")
    CONTINUE_BTN = (By.ID, "continue")
    TOTAL_VALUE = (By.XPATH, "//div[@class='summary_total_label']")

    def __init__(self, driver, url):
        self.driver = driver
        self.url = url
        self.wait = WebDriverWait(self.driver, 20)

    def open_shop(self):
        self.driver.get("https://www.saucedemo.com/")

    def authorization_shop(self, login_input, password_input):
        login_input = self.wait.until(
            EC.presence_of_element_located(self.LOGIN))
        login_input.send_keys("standard_user")
        password_input = self.wait.until(
            EC.presence_of_element_located(self.PASSWORD))
        password_input.send_keys("secret_sauce")
        self.driver.find_element(*self.LOGIN_BTN).click()

    def get_add_product(self):
        self.wait.until(EC.presence_of_element_located
                        (self.SAUCE_LABS_BACKPACK)).click()
        self.wait.until(EC.presence_of_element_located
                        (self.SAUCE_LABS_BOLT_T_SHIRT)).click()
        self.wait.until(EC.presence_of_element_located
                        (self.SAUCE_LABS_ONESIE)).click()
        self.wait.until(EC.presence_of_element_located
                        (self.BASKET)).click()

    def order_form(self, firstname_input, lastname_input, index_input):
        self.wait.until(EC.presence_of_element_located
                        (self.CHECKOUT_BTN)).click()

        firstname_input = self.wait.until(EC.presence_of_element_located
                                          (self.FIRSTNAME))
        firstname_input.send_keys("Рита")

        lastname_input = self.wait.until(EC.presence_of_element_located
                                         (self.LASTNAME))
        lastname_input.send_keys("Колточихина")

        index_input = self.wait.until(EC.presence_of_element_located
                                      (self.INDEX))
        index_input.send_keys("633210")

        self.wait.until(EC.presence_of_element_located
                        (self.CONTINUE_BTN)).click()

    def get_total(self):
        self.wait.until(EC.presence_of_element_located(self.TOTAL_VALUE))
        self.wait.until(EC.text_to_be_present_in_element
                        (self.TOTAL_VALUE, "Total: $58.29"))
        result_element = self.driver.find_element(*self.TOTAL_VALUE)
        return result_element.text
