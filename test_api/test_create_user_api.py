import pytest
import requests
from datetime import datetime

CREATE_URL = "https://reqres.in/api/users"

CASOS_USUARIO = [

        {
            "name": "Matias QA",
            "job": "tester"
        },

        {
            "name": "Darkebys",
            "job": "automation engineer"
        }
]

@pytest.mark.api
@pytest.mark.parametrize(
    "payload",
    CASOS_USUARIO
)
def test_create_user(payload):

    response = requests.post(CREATE_URL, json=payload)
    assert response.status_code == 201 
    data = response.json()
    assert data["name"] == payload["name"]
    assert "id" in data
    assert "createdAt" in data

    assert str(datetime.now().year) in data["createdAt"]