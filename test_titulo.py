import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_pages import LoginPage

# validar titulo de la pagina
def test_validar_titulo(driver):

    login_page = LoginPage(driver)

    login_page.login(
        "problem_user",
        "secret_sauce"
    )

    titulo = driver.find_element(
        By.CLASS_NAME,
        "app_logo"
    )

    assert titulo.text == "Swag Labs", "El titulo de la pagina es el esperado"