import pytest
from selenium.webdriver.common.by import By
from pages.login_pages import LoginPage

@pytest.mark.smoke
 # validar que el menú de navegación esté presente

def test_validar_menu(driver):

    login_page = LoginPage(driver)

    login_page.login(
        "problem_user",
        "secret_sauce"
    )

    menu = driver.find_element(
        By.ID,
        "react-burger-menu-btn"
    )

    assert menu.is_displayed(), \
        "El menú de navegación está presente"