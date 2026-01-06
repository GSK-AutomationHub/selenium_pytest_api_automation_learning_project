import pytest
import requests
import json

base_url = 'http://api.zippopotam.us/'

data_set = [
    ('US',80014,'Aurora'),
    ('IT',50123,'Firenze'),
    ('NL',3825,'Vathorst'),
    ('CA','B2A','North Sydney South Central')
]

@pytest.mark.parametrize('country,postalcode,place', data_set)
def test_get_places_by_postal_code(country, postalcode, place):
    print("#################### places by postal code ####################")
    response = requests.get(base_url + f'{country}/{postalcode}')
    assert response.status_code == 200, 'incorrect status code'
    assert response.headers['Content-Type'].__contains__('application/json'), 'incorrect header'
    assert response.json()['places'][0].get('place name') == place
    print(f'response content is {json.dumps(response.json(),indent=4)}')
