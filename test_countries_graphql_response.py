from audioop import cross
from turtledemo.chaos import coosys

import requests

query = """
{
  countries {
    code
    name
    emoji
  }
}
"""
payload = {"query": query}
def test_countries_graphql_response():
    response = requests.post('https://countries.trevorblades.com/graphql', json = payload )
    assert response.status_code == 200
    body = response.json()
    print(body['data']['countries'][104])
    assert 'India' in body['data']['countries'][104]['name']

