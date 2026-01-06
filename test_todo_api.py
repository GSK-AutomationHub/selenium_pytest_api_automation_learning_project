import allure
import pytest
import requests
from helper_functions import *

@allure.title("Ping Endpoint")
@allure.description("This test attempts to ping the endpoint to check server up & running")
@allure.tag("smoke")
@allure.severity(allure.severity_level.CRITICAL)
@allure.label("owner", "Ganesh K")
@allure.link("https://todo.pixegami.io", name="pixegami")
def test_endpoint_call():
    response = requests.get("https://todo.pixegami.io")
    print("\njason response is - ",response.json())
    print("text response is - ",response.text)
    print("url is - ",response.url)
    print("content is - ",response.content)
    print("header info is - ",response.headers)
    print("cookies info is - ",response.cookies)
    print("status code is - ",response.status_code)
    assert response.status_code == 200

@allure.title("Test Create Object")
@allure.description("This test attempts to create new object")
@allure.tag("regression")
@allure.severity(allure.severity_level.NORMAL)
@allure.label("owner", "Ganesh K")
@allure.link("https://api.restful-api.dev", name="api.restful-api")
def test_create_object():
    # create task
    payload = new_object_payload()
    create_object_response = create_object(payload)
    create_object_data = create_object_response.json()
    print(create_object_data)
    task_id = create_object_data['id']

    # get task
    get_object_response = get_object(task_id)
    get_object_data = get_object_response.json()

    # assertions
    assert create_object_response.status_code == 200
    assert get_object_response.status_code == 200
    assert get_object_data['name'] == payload['name']
    assert get_object_data['data']['CPU model'] == payload['data']['CPU model']
    assert get_object_data['data']['Hard disk size'] == payload['data']['Hard disk size']

@allure.title("Test Update Object")
@allure.description("This test attempts to update the object")
@allure.tag("regression")
@allure.severity(allure.severity_level.NORMAL)
@allure.label("owner", "Ganesh K")
@allure.link("https://api.restful-api.dev", name="api.restful-api")
def test_update_object():
    # create object
    payload = new_object_payload()
    create_object_response = create_object(payload)
    create_object_data = create_object_response.json()
    task_id = create_object_data['id']

    # update object
    new_payload = {
        "name": "Lenovo Laptop",
        "data": {
            "year": 2012,
            "price": 30000,
            "CPU model": "Intel Core i5",
            "Hard disk size": "5 TB"
        }
    }
    update_object_response = update_object(new_payload,task_id)
    update_object_data = update_object_response.json()

    # assertion validate changes
    assert create_object_response.status_code == 200
    assert update_object_response.status_code == 200
    assert update_object_data['data']['CPU model'] == new_payload['data']['CPU model']
    assert update_object_data['data']['Hard disk size'] == new_payload['data']['Hard disk size']

