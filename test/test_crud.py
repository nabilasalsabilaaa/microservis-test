import requests

BASE_URL = "http://127.0.0.1:8000"

def test_create_item():
    res = requests.post(f"{BASE_URL}/items", json={
        "name": "Laptop"
    })
    assert res.status_code == 200


def test_get_items():
    res = requests.get(f"{BASE_URL}/items")
    assert res.status_code == 200


def test_delete_item():
    res = requests.delete(f"{BASE_URL}/items/0")
    assert res.status_code == 200