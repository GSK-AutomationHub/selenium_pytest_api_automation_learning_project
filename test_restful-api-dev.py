import json
import requests
import pytest
import faker


base_url = "https://api.restful-api.dev/"
endpoint = "objects"
url = base_url + endpoint

fake = faker.Faker()

payload = {
   "name": "iPad Pro 15",
   "data": {
      "year": fake.year(),
      "price": fake.pricetag(),
      "CPU model": "Intel Core i9",
      "Hard disk size": "2 TB"
   }
}

update_object_payload = {
   "name": "iPhone Pro 21",
   "data": {
      "year": fake.year(),
      "price": fake.pricetag(),
      "CPU model": "Intel Core i9",
      "Hard disk size": "2 TB"
   }
}


header = {
    "Content-Type": "application/json"
}



def test_add_object():
    # create object
    post_response = add_object()
    object_id = post_response.json()["id"]

    # get object
    get_response = get_object_id(object_id)

    # assert
    assert post_response.status_code == 200
    assert get_response.status_code == 200
    assert get_response.json()["name"] == payload["name"]
    assert get_response.json()["data"]["price"] == payload["data"]["price"]

def test_update_object():
    # create object
    post_response = add_object()
    object_id = post_response.json()["id"]

    # update object
    update_response = update_object(object_id)

    # get object
    get_response = get_object_id(object_id)

    # assert
    assert check_response_status_code(post_response, 200)
    assert check_response_status_code(update_response,200)
    assert check_response_status_code(get_response,200)
    assert update_response.json()["id"] == object_id
    assert object_id is not None and object_id.isalnum()
    assert get_response.json()["name"] == update_object_payload["name"]
    assert get_response.json()["data"]["year"] == update_object_payload["data"]["year"]
    assert get_response.json()["data"]["price"] == update_object_payload["data"]["price"]


# helper functions
def add_object():
    return requests.post(url=url, headers=header, data=json.dumps(payload))

def get_object_id(object_id):
    return requests.get(url=url + f"/{object_id}")

def update_object(object_id):
    return requests.put(url = url + f"/{object_id}",headers=header ,json=update_object_payload)

def check_response_status_code(response, status_code):
    if response.status_code == status_code:
        return True
    else:
        print(f" actual response status code {response.status_code}",
              f"not matching with expected {status_code}")