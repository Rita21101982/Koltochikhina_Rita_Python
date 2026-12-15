import pytest
from selenium import webdriver
from pages.shop_page import ShopPage


@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_shop(driver):
    shop_page = ShopPage(driver, "https://www.saucedemo.com/")
    shop_page.open_shop()
    shop_page.authorization_shop("standard_user", "secret_sauce")
    shop_page.get_add_product()
    shop_page.order_form("Рита", "Колточихина", "633210")
    shop_page.get_total()

    assert shop_page.get_total() == "Total: $58.29"
