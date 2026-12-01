"""
5. Building on the script from exercise 4, add a description to the the IP address object that you just created. Accomplish this using an HTTP PUT. The HTTP PUT operation will require all of the mandatory fields in the object (in this case, the "address" field). Print the status code and the response.json() from your PUT operation. The HTTP PUT operation will use same URL as exercise 4b (i.e. the URL of the newly created IP address object including its ID).

"""
import os
from pprint import pprint
import requests
import json #required for POST
from urllib3.exceptions import InsecureRequestWarning

requests.packages.urllib3.disable_warnings(category=InsecureRequestWarning)

# Constants
BASE_URL = "http://127.0.0.1:8000/api/"
address_id = input("Input address id from exercise 4 - it was 1: ")


def main():
    token = os.environ["NB_TOKEN"]

    # Construct request headers step-by-step using key assignment
    http_headers = {}
    http_headers["Content-Type"] = "application/json"
    http_headers["accept"] = "application/json"
    http_headers["Authorization"] = f"Bearer {token}"

    #Required IP address
    data = {"address": "192.168.0.231/32", "description": "REST-API testing"}

    #POST to Netbox
    
    print("Retrive the description")
    #New URL specific to our new IP address object - 1
    url = f"{BASE_URL}ipam/ip-addresses/{address_id}/"
    resp = requests.put(url, headers=http_headers, verify=False, data=json.dumps(data))
    print("-" *25)
    print(f"Response code is : {resp.status_code}")
    pprint(resp.json())

if __name__ == "__main__":
    main()

"""
nput address id from exercise 4 - it was 1: 1
Retrive the description
-------------------------
Response code is : 200
{'address': '192.168.0.231/32',
 'assigned_object': None,
 'assigned_object_id': None,
 'assigned_object_type': None,
 'comments': '',
 'created': '2026-12-01T22:00:30.899547Z',
 'custom_fields': {},
 'description': 'REST-API testing',
 'display': '192.168.0.231/32',
 'display_url': 'http://127.0.0.1:8000/ipam/ip-addresses/1/',
 'dns_name': '',
 'family': {'label': 'IPv4', 'value': 4},
 'id': 1,
 'last_updated': '2026-12-01T23:11:26.405489Z',
 'nat_inside': None,
 'nat_outside': [],
 'owner': None,
 'role': None,
 'status': {'label': 'Active', 'value': 'active'},
 'tags': [],
 'tenant': None,
 'url': 'http://127.0.0.1:8000/api/ipam/ip-addresses/1/',
 'vrf': None}
(.venv) root@ubuntu:~/Python-Automation/Netbox-class11#
"""
