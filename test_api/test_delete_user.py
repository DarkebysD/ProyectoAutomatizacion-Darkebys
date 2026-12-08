import pytest
import requests

delete_url = "https://reqres.in/api/users/2"

@pytest.mark.api
def test_delete_user():
    response = requests.delete(delete_url)
    assert response.status_code == 204

    