import pytest

from pages.login_pages import LoginPage

from utils.datos import (
    leer_csv_login
)

CASOS_LOGIN = leer_csv_login(
    "datos/login.csv"
)

@pytest.mark.parametrize(
    "usuario,clave,debe_funcionar",
    CASOS_LOGIN
)
def test_login(
    driver, 
    usuario, 
    clave, 
    debe_funcionar
    ):

    login_pages = LoginPage(driver)

    print(
        usuario,
        clave,
        debe_funcionar
    )

    if debe_funcionar:
        assert login_pages.hay_error() == False
    else:
        assert login_pages.hay_error() == True
