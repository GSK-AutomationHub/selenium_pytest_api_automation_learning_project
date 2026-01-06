import json

import requests
import pytest

def test_search_asteroids_with_success():
    # Arrange:
    api_key = "DEMO_KEY"
    #Act:
    response = make_request(api_key)
    #Assertion:
    assert response.status_code == 200  # Validation of status code
    data = response.json()
    # Assertion of body response content:
    assert len(data) > 0
    assert data["element_count"] > 0


def make_request(api_key):
    base_url = "https://api.nasa.gov/neo/rest/v1/feed"
    param = {
        "api_key": api_key
    }
    # response = requests.get(f'{base_url}?api_key={api_key}')
    response = requests.get(url=base_url, params=param)
    return response