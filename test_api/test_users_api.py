import pytest
import requests

URL = "https://reqres.in/api/users?page=2"

@pytest.mark.api
def test_get_users():
    response = requests.get(URL)
    data = response.json()

    for usuario in data["data"]:
     assert "id" in usuario
     assert "email" in usuario
     assert "first_name" in usuario
     assert "last_name" in usuario
     assert usuario["avatar"].endswith(".jpg")

     assert "application/json" in response.headers["Content-Type"]
     assert response.elapsed.total_seconds() < 1