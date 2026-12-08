from urllib import response

import pytest
import requests
from utils.logger import logger

URL = "https://reqres.in/api/users?page=2"

@pytest.mark.api
def test_get_users():

    logger.info("PRUEBA DE LOGGER")

    response = requests.get(URL)

    assert True

    response = requests.get(URL)

    assert response.status_code == 200

    data = response.json()

    for usuario in data["data"]:
     assert "id" in usuario
     assert "email" in usuario
     assert "first_name" in usuario
     assert "last_name" in usuario
     assert usuario["avatar"].endswith(".jpg")

     assert "application/json" in response.headers["Content-Type"]
     assert response.elapsed.total_seconds() < 1