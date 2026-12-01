"""
6. Use an HTTP DELETE and Python-requests to delete the IP address object that you just created. Remember to reference the ID of your object.
"""


import os
from pprint import pprint
import requests
import json #required for POST
from urllib3.exceptions import InsecureRequestWarning

requests.packages.urllib3.disable_warnings(category=InsecureRequestWarning)

# Constants
BASE_URL = "http://127.0.0.1:8000/api/"
address_id = input("Input address id from exercise 4 - it was 1:- ")


def main():
    token = os.environ["NB_TOKEN"]

    # Construct request headers step-by-step using key assignment
    http_headers = {}
    http_headers["Content-Type"] = "application/json"
    http_headers["accept"] = "application/json"
    http_headers["Authorization"] = f"Bearer {token}"

    

    #POST to Netbox
    
    print("Retrive the description")
    #New URL specific to our new IP address object - 1
    url = f"{BASE_URL}ipam/ip-addresses/{address_id}/"
    resp = requests.delete(url, headers=http_headers, verify=False)
    print("-" *25)
    print(f"Response code is : {resp.status_code}")
    pprint(resp.json())

if __name__ == "__main__":
    main()

"""
Input address id from exercise 4 - it was 1:- 2
Retrive the description
-------------------------
Response code is : 204
Traceback (most recent call last):
  File "/root/Python-Automation/.venv/lib/python3.12/site-packages/requests/models.py", line 1116, in json
    return complexjson.loads(self.text, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/json/__init__.py", line 346, in loads
    return _default_decoder.decode(s)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/json/decoder.py", line 337, in decode
    obj, end = self.raw_decode(s, idx=_w(s, 0).end())
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/lib/python3.12/json/decoder.py", line 355, in raw_decode
    raise JSONDecodeError("Expecting value", s, err.value) from None
json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "/root/Python-Automation/Netbox-class11/exercise6.py", line 41, in <module>
    main()
  File "/root/Python-Automation/Netbox-class11/exercise6.py", line 38, in main
    pprint(resp.json())
           ^^^^^^^^^^^
  File "/root/Python-Automation/.venv/lib/python3.12/site-packages/requests/models.py", line 1120, in json
    raise RequestsJSONDecodeError(e.msg, e.doc, e.pos)
requests.exceptions.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
(.venv) root@ubuntu:~/Python-Automation/Netbox-class11#

our DELETE actually succeeded—NetBox deleted object ID 2 and returned Response code is : 204 (204 No Content).

The traceback happened only because your exercise6.py still had pprint(resp.json()) on line 38, and 204 responses have an empty body (""), so json.loads has nothing to parse (Expecting value: line 1 column 1 (char 0)).
"""
