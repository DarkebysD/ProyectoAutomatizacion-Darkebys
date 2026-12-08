import pytest
import requests
from datetime import datetime

update_url = "https://reqres.in/api/users/2"

@pytest.mark.api
def test_update_user():
    payload = {
        "name": "Matias QA",
        "job": "tester"
    }

    response = requests.put(update_url, json=payload)
    print(response.json())
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == payload["name"]
    assert data["job"] == payload["job"]
    assert "updatedAt" in data

    assert str(datetime.now().year) in data["updatedAt"]
    

