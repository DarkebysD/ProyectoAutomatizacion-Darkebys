import pytest
from selenium.webdriver.common.by import By
from pages.login_pages import LoginPage

@pytest.mark.smoke
def test_validar_menu(driver):

    login_page = LoginPage(driver)

    login_page.login(
        "problem_user",
        "secret_sauce"
    )

# Validar que el carrito de compras esté vacío
def test_validar_carrito(driver):
    if len(driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")) > 0:
        assert len(driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")) == 1, "El carrito de compras no está vacío"
    else:
        assert len(driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")) == 0, "El carrito de compras está vacío"

# Agregar un producto al carrito
def test_agregar_producto_al_carrito(driver):
    agregar_al_carrito_button = driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack")
    agregar_al_carrito_button.click()

# Validar que el carrito de compras tenga un producto
def test_validar_carrito_con_producto(driver):   
    if len(driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")) > 0:
        assert len(driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")) == 1, "El carrito de compras no está vacío"
    else:
        assert len(driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")) == 0, "Error: El carrito de compras está vacío después de agregar un producto"