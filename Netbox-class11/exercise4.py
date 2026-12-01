"""
4a. Using an HTTP POST and the Python-requests library, create a new IP address in NetBox. This IP address object should be a /32 from the 192.0.2.0/24 documentation block. Print out the status code and the returned JSON.

The HTTP headers for this request should look as follows:

http_headers = {}
http_headers["Content-Type"] = "application/json"
http_headers["accept"] = "application/json"
http_headers["Authorization"] = f"Token {token}"

The URL for the HTTP POST is:

https://netbox.lasthop.io/api/ipam/ip-addresses/

The JSON payload data for this request should be similar to the following:

data = {"address": "192.0.2.100/32"}
"""
import os
from pprint import pprint
import requests
import json #required for POST
from urllib3.exceptions import InsecureRequestWarning

requests.packages.urllib3.disable_warnings(category=InsecureRequestWarning)

# Constants
BASE_URL = "http://127.0.0.1:8000/api/"


def main():
    token = os.environ["NB_TOKEN"]

    # Construct request headers step-by-step using key assignment
    http_headers = {}
    http_headers["Content-Type"] = "application/json"
    http_headers["accept"] = "application/json"
    http_headers["Authorization"] = f"Bearer {token}"

    #Required IP address
    data = {"address": "192.168.0.231/32"}

    #POST to Netbox
    resp = requests.post(f"{BASE_URL}ipam/ip-addresses/", headers=http_headers, verify=False, data=json.dumps(data))
    print()
    print("Creating IP addres object")
    print(f"Response code: {resp.status_code}")
    print("Returned JSON")
    print("*" *60)
    pprint(resp.json())

    #Now fetch IP that is POSTed and print
    print("Retrive the posted IP")
    address_id = resp.json()["id"]
    #New URL specific to our new IP address object
    url = f"{BASE_URL}ipam/ip-addresses/{address_id}/"
    resp = requests.get(url, headers=http_headers, verify=False)
    print("-" *25)
    pprint(resp.json())

    print(f"IP Address: {address_id}")

if __name__ == "__main__":
    main()
"""
(.venv) root@ubuntu:~/Python-Automation/Netbox-class11# python3 exercise4.py

Creating IP addres object
Response code: 201
Rrutrned JSON
************************************************************
{'address': '192.168.0.231/32',
 'assigned_object': None,
 'assigned_object_id': None,
 'assigned_object_type': None,
 'comments': '',
 'created': '2026-12-01T22:00:30.899547Z',
 'custom_fields': {},
 'description': '',
 'display': '192.168.0.231/32',
 'display_url': 'http://127.0.0.1:8000/ipam/ip-addresses/1/',
 'dns_name': '',
 'family': {'label': 'IPv4', 'value': 4},
 'id': 1,
 'last_updated': '2026-12-01T22:00:30.899646Z',
 'nat_inside': None,
 'nat_outside': [],
 'owner': None,
 'role': None,
 'status': {'label': 'Active', 'value': 'active'},
 'tags': [],
 'tenant': None,
 'url': 'http://127.0.0.1:8000/api/ipam/ip-addresses/1/',
 'vrf': None}
Retrive the posted IP
-------------------------
{'address': '192.168.0.231/32',
 'assigned_object': None,
 'assigned_object_id': None,
 'assigned_object_type': None,
 'comments': '',
 'created': '2026-12-01T22:00:30.899547Z',
 'custom_fields': {},
 'description': '',
 'display': '192.168.0.231/32',
 'display_url': 'http://127.0.0.1:8000/ipam/ip-addresses/1/',
 'dns_name': '',
 'family': {'label': 'IPv4', 'value': 4},
 'id': 1,
 'last_updated': '2026-12-01T22:00:30.899646Z',
 'nat_inside': None,
 'nat_outside': [],
 'owner': None,
 'role': None,
 'status': {'label': 'Active', 'value': 'active'},
 'tags': [],
 'tenant': None,
 'url': 'http://127.0.0.1:8000/api/ipam/ip-addresses/1/',
 'vrf': None}
IP Address: 1



****************************************
They look identical because both requests return the **JSON representation of the exact same IP address object (`id: 1`)**—one right after creation (`POST`) and one right after reading it back by ID (`GET`).

### Why Both Blocks Match

* **First block (`POST` to `/api/ipam/ip-addresses/`):** NetBox creates the IP object and echoes back the full JSON record that was just saved (`id: 1`, `address: '192.168.0.231/32'`).
* **Second block (`GET` to `/api/ipam/ip-addresses/1/`):** Your script then calls `GET` on that single resource's URL and prints its JSON body—which is that same saved record in the database.

### How to Tell They Were Two Separate API Calls

* The **first** block came from `resp = requests.post(...)` after `Creating IP addres object` (`Response code: 201`).
* The **second** block came from `resp = requests.get(url, ...)` after `Retrive the posted IP`, where `url` resolved to `[http://127.0.0.1:8000/api/ipam/ip-addresses/1/](http://127.0.0.1:8000/api/ipam/ip-addresses/1/)`.
* Nothing changed between the `POST` and the `GET` (no `PATCH` update happened in between), so the stored object has the exact same fields in both responses.

If you later send a `PATCH` to `/api/ipam/ip-addresses/1/` to change a field (like `description` or `dns_name`), a subsequent `GET` to `/api/ipam/ip-addresses/1/` will show that updated value.
"""
