import json
from http.client import responses
from xml.etree.ElementTree import indent

import pytest
import requests


class TestPathQueryParams:


    base_url = "https://reqres.in/"
    path = f"api/users"
    url = base_url + path

    user_info = [(2, "Janet", 'endless social media content')]
    @pytest.mark.parametrize("user_id,user_name,support_text", user_info)
    def test_path_param(self,user_id, user_name, support_text):
        response = requests.get(f"{self.url}/{user_id}")
        assert response.status_code == 200, "invalid get request"
        assert self.verify_user_id_from_response(response, user_id)
        assert self.verify_firstname_from_response(response, user_name)
        assert self.verify_support_text_from_response(response, support_text)


    def test_query_param(self):
        params = {"page":3, "per_page":4}
        header = {"x-api-key": "reqres-free-v1"}
        response = requests.get(self.url,headers=header, params=params)
        print(json.dumps(response.json(), indent=4, sort_keys=True))

    def verify_user_id_from_response(self,response, user_id):
        if response.json()['data']['id'] == user_id:
            print(f"user id from api response i.e. {response.json()['data']['id']} "
                  f"matching with expected user id i.e. {user_id}")
            return True
        else:
            return False


    def verify_firstname_from_response(self,response, user_name):
        if response.json()['data']['first_name'] == "Janet":
            print(f"user first name from api response i.e. '{response.json()['data']['first_name']}'"
                  f" matching with expected user name '{user_name}' ")
            return True
        else:
            return False


    def verify_support_text_from_response(self,response, support_text):
        if response.json()['support']['text'].__contains__(support_text):
            print(f"support text from api response '{response.json()['support']['text']}' "
                  f"contains expected phrase '{support_text}' ")
            return True
        else:
            return False
