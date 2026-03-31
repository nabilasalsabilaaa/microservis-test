import requests

BASE_URL = "http://127.0.0.1:8000"

def test_access_denied():
    res = requests.delete(f"{BASE_URL}/items/999")
    assert res.status_code == 404