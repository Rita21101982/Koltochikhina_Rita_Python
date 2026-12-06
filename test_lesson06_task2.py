from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_session_storage_auth():
    driver = webdriver.Chrome()
    wait = WebDriverWait(driver, 15)
    driver.delete_all_cookies()
    driver.get("https://gitflic.ru/")

    # Добавляем cookie с токеном авторизации
    user1 = driver.add_cookie({
        "name": "SESSION",
        "value": "NWNiM2Q0MDgtM2QwOS00NzkwLTkxY2QtMDdmYTUwY2RmZTU1",
        "domain": "gitflic.ru"
    })

    driver.add_cookie({
        "name": "cookiesAccepted",
        "value": "true",
        "domain": "gitflic.ru"
    })

    driver.refresh()

    driver.get("https://gitflic.ru/project?sort=updated_at&direction=ASC")
    url_user1 = driver.current_url
    print("URL user1: ", url_user1)

    driver.delete_all_cookies()

    driver.refresh()
    
    user2 = driver.add_cookie({
        "name": "SESSION",
        "value": "OThmM2Q0MmQtYWQyYy00YjYyLWFlNzEtYzc3NGQ1MDRlZTdm",
        "domain": "gitflic.ru"
    })

    driver.add_cookie({
        "name": "cookiesAccepted",
        "value": "true",
        "domain": "gitflic.ru"
    })

    driver.refresh()

    driver.get("https://gitflic.ru/project?sort=updated_at&direction=ASC")
    url_user2 = driver.current_url
    print("URL user2: ", url_user2)

    assert url_user1 != url_user2, "URL user1 = URL user2. Авторизация не работает!"
    print("URL пользователей различаются. Авторизация работает.")

    driver.quit()
