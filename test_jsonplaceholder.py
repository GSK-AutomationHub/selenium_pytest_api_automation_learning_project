import requests
import json
import pytest

base_url = 'https://jsonplaceholder.typicode.com/'
user_data_1 = [
    (1,'Leanne Graham','Romaguera-Crona','Kulas Light'),
    (2,'Ervin Howell','Deckow-Crist','Victor Plains'),
    (9,'Glenna Reichert','Yost and Sons','Dayna Park')
]

@pytest.mark.parametrize('id,name,company,street', user_data_1 )
def test_get_user_by_id(id,name,company,street):
    response = requests.get(base_url+f'users/{id}')
    assert response.json()['name'] == name
    assert response.json()['company']['name'] == company
    assert response.json()['address'].get('street') == street
    print(f'response status code is {response.status_code}')
    print(f'response content is {json.dumps(response.json(), indent=4)}')


user_data_2 = [
    (2, 'Samantha', 'Romaguera-Jacobson'),
    (7,'Maxime_Nienow','Abernathy Group')
]
@pytest.mark.parametrize('id,username,company', user_data_2 )
def test_get_user(id,username,company):
    response = requests.get(base_url+'users')
    assert response.json()[id]['username'] == username
    assert response.json()[id]['company']['name'] == company
    print(f'response status code is {response.status_code}')

