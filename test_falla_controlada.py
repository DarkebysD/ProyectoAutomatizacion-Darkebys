import pytest
from selenium.webdriver.common.by import By
from pages.login_pages import LoginPage

def test_falla_controlada(driver):

    driver.get(
        "https://www.saucedemo.com"
    )

    assert False