import requests

URL = "https://reqres.in/api/users?page=2"

def test_api_users():
    response = requests.get(URL)
    print(response.status_code)
    assert response.status_code == 200
    