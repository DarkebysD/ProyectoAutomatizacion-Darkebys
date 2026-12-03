import pytest
from pages.login_pages import LoginPage

@pytest.mark.smoke    
# Ingreso de credenciales

def test_ingreso_credenciales(driver):

    login_page = LoginPage(driver)

    login_page.login(
        "problem_user",
        "secret_sauce"
    )
    print(driver.current_url)

    assert "inventory" in driver.current_url