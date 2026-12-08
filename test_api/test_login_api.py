import pytest
import requests
from utils.logger import logger

LOGIN_URL = "https://reqres.in/api/login"

CASOS_LOGIN_API = [
(
        {
            "email": "eve.holt@reqres.in",
            "password": "cityslicka"
        },
        200),
(
        {
            "email": "eve.holt@reqres.in"
        },
        400)
]

@pytest.mark.api
@pytest.mark.parametrize(
    "payload,status_esperado",
    CASOS_LOGIN_API
)
def test_login_api(
    payload,
    status_esperado
):

    logger.info(
        f"Iniciando caso login API: {payload}"
    )

    response = requests.post(
        LOGIN_URL,
        json=payload
    )

    logger.info(
        f"Status recibido: {response.status_code}"
    )

    assert response.status_code == status_esperado