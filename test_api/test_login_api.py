import pytest
import requests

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
    response = requests.post(LOGIN_URL, json=payload)
    assert response.status_code == status_esperado

    if status_esperado == 200:
        data = response.json()
        assert "token" in data