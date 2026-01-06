import requests
import uuid

ENDPOINT = 'https://api.restful-api.dev'
# Helper functions

def create_object(payload):
    return requests.post(ENDPOINT + "/objects", json=payload)


def get_object(tak_id):
    return requests.get(ENDPOINT + "/objects" + f"/{tak_id}")


def update_object(new_payload,task_id):
    return requests.put(ENDPOINT + "/objects" + f"/{task_id}", json=new_payload)

def delete_object(task_id):
    requests.delete(ENDPOINT + "/objects" + f"/{task_id}")

def new_object_payload():
    name = f"test_item_{uuid.uuid4().hex}"
    return {
        "name": name,
        "data": {
            "year": 2014,
            "price": 25000,
            "CPU model": "Intel Core i3",
            "Hard disk size": "2 TB"
        }
    }
