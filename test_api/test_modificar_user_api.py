import pytest
import requests

patch_url = "https://reqres.in/api/users/2"

@pytest.mark.api
def test_patch_user():
    payload = {
        "job": "qa engineer"
    }

    response = requests.patch(patch_url, json=payload)
    print(response.json())
    assert response.status_code == 200
    data = response.json()
    assert data["job"] == payload["job"]

    assert "updatedAt" in data