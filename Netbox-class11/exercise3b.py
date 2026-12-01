"""
Retrieve a list of all the devices in NetBox. This will require authentication. As in the previous task, create your headers manually and pass them into your request. In order to perform the NetBox authentication, you should do the following:

"""
import os
from pprint import pprint
import requests
from urllib3.exceptions import InsecureRequestWarning

requests.packages.urllib3.disable_warnings(category=InsecureRequestWarning)

# Constants
BASE_URL = "http://127.0.0.1:8000/api/dcim/devices/"


def main():
    token = os.environ["NB_TOKEN"]

    # Construct request headers step-by-step using key assignment
    http_headers = {}
    http_headers["accept"] = "application/json"
    http_headers["Authorization"] = f"Bearer {token}"

    # Get top level endpoints
    resp = requests.get(BASE_URL, headers=http_headers, verify=False)

    print()
    results = resp.json()["results"]

#NetBox wraps list endpoints in a top-level dictionary with count, next, previous, and results. Indexing ["results"] gives you a list of dict objects—one dictionary per device in NetBox.




    for dev in results:

     print()
     print("*" *60)
     device = dev["display"]
     location = dev["site"]["name"]
     manufacturer = dev["device_type"]["manufacturer"]["name"]
     status = dev["status"]["label"]
     print(device)
     print("-" * 10)
     print(f"Location: {location}")
     print(f"Vendor: {manufacturer}")
     print(f"Status: {status}")
     print("-" * 60)
     print()


if __name__ == "__main__":
    main()
"""
.venv) root@ubuntu:~/Python-Automation/Netbox-class11# python3 exercise3b.py


************************************************************
MX480-r183
----------
Location: Quincy
Vendor: Juniper
Status: Active
------------------------------------------------------------


************************************************************
MX10003-r011
----------
Location: Quincy
Vendor: Juniper
Status: Active
------------------------------------------------------------

(.venv) root@ubuntu:~/Python-Automation/Netbox-class11#
"""
