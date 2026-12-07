import requests

URL = "https://reqres.in/api/users?page=2"

response = requests.get(URL)

data = response.json()

for usuario in data["data"]:
    assert "id" in usuario
    assert "email" in usuario
    assert "first_name" in usuario
    assert "last_name" in usuario
    assert usuario["avatar"].endswith(".jpg")