import requests

BASE_URL = "http://127.0.0.1:8000"

def test_register():
    res = requests.post(f"{BASE_URL}/register", json={
        "username": "user1",
        "password": "123"
    })
    assert res.status_code == 200


def test_login():
    res = requests.post(f"{BASE_URL}/login", json={
        "username": "user1",
        "password": "123"
    })
    assert res.status_code == 200
    assert "token" in res.json()