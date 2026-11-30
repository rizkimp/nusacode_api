import requests
from config.config import *

def test_get_airport_id():
    response = requests.get(f"{base_url}airports")
    assert response.status_code == 200
    assert response.json()["data"] is not None
    print(response.status_code)
    print(response.text)