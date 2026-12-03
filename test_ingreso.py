import pytest
from pages.login_pages import LoginPage

@pytest.mark.smoke
#Validacion de ingreso exitoso
def test_validacion_ingreso(driver):

    login_page = LoginPage(driver)

    login_page.login(
        "problem_user",
        "secret_sauce"
    )
    
#validar Url de la pagina
def test_validar_url(driver):

    assert driver.current_url == \
        "https://www.saucedemo.com/inventory.html"