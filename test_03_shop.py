from time import sleep
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By


def test_shop():
    driver = webdriver.Firefox()
    driver.maximize_window()
    driver.get("https://www.saucedemo.com/")

    wait = WebDriverWait(driver, 10)
    driver.find_element(By.CSS_SELECTOR, "#user-name").send_keys(
        "standard_user"
    )

    driver.find_element(By.CSS_SELECTOR, "#password").send_keys(
            "secret_sauce"
    )

    driver.find_element(
        By.CSS_SELECTOR, "#login-button").click()

    driver.find_element(
        By.CSS_SELECTOR, "#add-to-cart-sauce-labs-backpack").click()

    driver.find_element(
        By.CSS_SELECTOR, "#add-to-cart-sauce-labs-bolt-t-shirt").click()

    driver.find_element(
        By.CSS_SELECTOR, "#add-to-cart-sauce-labs-onesie").click()

    driver.find_element(
        By.CSS_SELECTOR, "a[aria-label='Cart, 3 items']").click()

    driver.find_element(
        By.ID, "checkout").click()

    wait = WebDriverWait(driver, 30)
    firstname_input = wait.until(EC.presence_of_element_located(
        (By.ID, "first-name")
    ))
    firstname_input.send_keys("Рита")

    lastname_input = wait.until(EC.presence_of_element_located(
        (By.ID, "last-name")
    ))
    lastname_input.send_keys("Колточихина")

    index_input = wait.until(EC.presence_of_element_located(
        (By.ID, "postal-code")
    ))
    index_input.send_keys("633210")

    driver.find_element(By.ID, "continue").click()

    total_summ_element = WebDriverWait(driver, 10).until(
        EC.text_to_be_present_in_element((By.XPATH, "//div[@class='summary_total_label']"), "$58.29")
    )
    assert total_summ_element, "Результат не равен $58.29"
    
    driver.quit()
