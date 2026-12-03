from concurrent.futures import wait

import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
from pages.login_pages import LoginPage

#Validacion de ingreso exitoso
def test_validacion_ingreso(driver):

    login_page = LoginPage(driver)

    login_page.login(
        "problem_user",
        "secret_sauce"
    )

    wait = WebDriverWait(driver, 10)

    assert wait.until(
        EC.presence_of_element_located(
            (By.CLASS_NAME, "inventory_list")
        )
    )
    
#validar Url de la pagina
def test_validar_url(driver):

    assert driver.current_url == \
        "https://www.saucedemo.com/inventory.html"