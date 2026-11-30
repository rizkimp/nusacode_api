import requests
from config.config import *

def test_clear_all_favorite(token):
    headers = {
        "Authorization": f"Bearer token={token}"
    }
    response = requests.delete(f"{base_url}favorites/clear_all",headers=headers)
    assert response.status_code == 204