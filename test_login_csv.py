import pytest

from pages.login_pages import LoginPage

from utils.datos import (
    leer_csv_login
)

CASOS_LOGIN = leer_csv_login(
    "datos/login.csv"
)

print(CASOS_LOGIN)
