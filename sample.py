
mydict = {
    "country": "United States",
    "country abbreviation": "US",
    "post code": "90210",
    "places": [
        {
            "place name": "Beverly Hills",
            "longitude": "-118.4065",
            "latitude": "34.0901",
            "state": "California",
            "state abbreviation": "CA"
        }
    ]
}

if type(mydict['places']) is list and len(mydict['places'])==1:
    print('test passed')