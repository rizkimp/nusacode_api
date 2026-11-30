import requests
from config.config import *
from data.data import EXPECTED_AIRPORT

def test_get_airport_id():
    response = requests.get(f"{base_url}airports/KIX")
    assert response.status_code == 200
    assert response.json()["data"]["id"] == EXPECTED_AIRPORT["airport_id"]
    assert response.json()["data"]["type"] == "airport"
    assert response.json()["data"]["attributes"]["name"] == "Kansai International Airport"
    assert response.json()["data"]["attributes"]["country"] == EXPECTED_AIRPORT["country"]
    assert response.json()["data"]["attributes"]["city"] == "Osaka"
    assert response.json()["data"]["attributes"]["iata"] == "KIX"
    assert response.json()["data"]["attributes"]["icao"] == "RJBB"
    assert response.json()["data"]["attributes"]["latitude"] == "34.427299"
    assert response.json()["data"]["attributes"]["longitude"] == "135.244003"
    assert response.json()["data"]["attributes"]["altitude"] == 26
    assert response.json()["data"]["attributes"]["timezone"] == "Asia/Tokyo"