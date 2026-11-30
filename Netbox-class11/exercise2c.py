
"""
2c. Execute another HTTP GET request to retrieve all of the endpoints under the "/api/dcim" parent. Pretty print out the response.json() from this output.
 This should be a dictionary with the key being the next part of the URL after "/api/dcim" and the value being the full URL.
"""

import os
from pprint import pprint
import requests
from urllib3.exceptions import InsecureRequestWarning

requests.packages.urllib3.disable_warnings(category=InsecureRequestWarning)

# Constants
BASE_URL = "http://127.0.0.1:8000/api/dcim/"


def main():
    token = os.environ["NB_TOKEN"]

    # Construct request headers step-by-step using key assignment
    http_headers = {}
    http_headers["accept"] = "application/json"
    http_headers["Authorization"] = f"Bearer {token}"

    # Get top level endpoints
    resp = requests.get(BASE_URL, headers=http_headers, verify=False)

    print()
    print("Response JSON:")
    pprint(resp.json())



if __name__ == "__main__":
    main()
"""
(.venv) root@ubuntu:~/Python-Automation/Netbox-class11# python3 exercise2c.py

Response JSON:
{'cable-bundles': 'http://127.0.0.1:8000/api/dcim/cable-bundles/',
 'cable-terminations': 'http://127.0.0.1:8000/api/dcim/cable-terminations/',
 'cables': 'http://127.0.0.1:8000/api/dcim/cables/',
 'connected-device': 'http://127.0.0.1:8000/api/dcim/connected-device/',
 'console-port-templates': 'http://127.0.0.1:8000/api/dcim/console-port-templates/',
 'console-ports': 'http://127.0.0.1:8000/api/dcim/console-ports/',
 'console-server-port-templates': 'http://127.0.0.1:8000/api/dcim/console-server-port-templates/',
 'console-server-ports': 'http://127.0.0.1:8000/api/dcim/console-server-ports/',
 'cooling-feeds': 'http://127.0.0.1:8000/api/dcim/cooling-feeds/',
 'cooling-intake-templates': 'http://127.0.0.1:8000/api/dcim/cooling-intake-templates/',
 'cooling-intakes': 'http://127.0.0.1:8000/api/dcim/cooling-intakes/',
 'cooling-outflow-templates': 'http://127.0.0.1:8000/api/dcim/cooling-outflow-templates/',
 'cooling-outflows': 'http://127.0.0.1:8000/api/dcim/cooling-outflows/',
 'cooling-sources': 'http://127.0.0.1:8000/api/dcim/cooling-sources/',
 'device-bay-templates': 'http://127.0.0.1:8000/api/dcim/device-bay-templates/',
 'device-bays': 'http://127.0.0.1:8000/api/dcim/device-bays/',
 'device-roles': 'http://127.0.0.1:8000/api/dcim/device-roles/',
 'device-types': 'http://127.0.0.1:8000/api/dcim/device-types/',
 'devices': 'http://127.0.0.1:8000/api/dcim/devices/',
 'front-port-templates': 'http://127.0.0.1:8000/api/dcim/front-port-templates/',
 'front-ports': 'http://127.0.0.1:8000/api/dcim/front-ports/',
 'interface-templates': 'http://127.0.0.1:8000/api/dcim/interface-templates/',
 'interfaces': 'http://127.0.0.1:8000/api/dcim/interfaces/',
 'inventory-item-roles': 'http://127.0.0.1:8000/api/dcim/inventory-item-roles/',
 'inventory-item-templates': 'http://127.0.0.1:8000/api/dcim/inventory-item-templates/',
 'inventory-items': 'http://127.0.0.1:8000/api/dcim/inventory-items/',
 'locations': 'http://127.0.0.1:8000/api/dcim/locations/',
 'mac-addresses': 'http://127.0.0.1:8000/api/dcim/mac-addresses/',
 'manufacturers': 'http://127.0.0.1:8000/api/dcim/manufacturers/',
 'module-bay-templates': 'http://127.0.0.1:8000/api/dcim/module-bay-templates/',
 'module-bay-types': 'http://127.0.0.1:8000/api/dcim/module-bay-types/',
 'module-bays': 'http://127.0.0.1:8000/api/dcim/module-bays/',
 'module-type-profiles': 'http://127.0.0.1:8000/api/dcim/module-type-profiles/',
 'module-types': 'http://127.0.0.1:8000/api/dcim/module-types/',
 'modules': 'http://127.0.0.1:8000/api/dcim/modules/',
 'platforms': 'http://127.0.0.1:8000/api/dcim/platforms/',
 'power-feeds': 'http://127.0.0.1:8000/api/dcim/power-feeds/',
 'power-outlet-templates': 'http://127.0.0.1:8000/api/dcim/power-outlet-templates/',
 'power-outlets': 'http://127.0.0.1:8000/api/dcim/power-outlets/',
 'power-panels': 'http://127.0.0.1:8000/api/dcim/power-panels/',
 'power-port-templates': 'http://127.0.0.1:8000/api/dcim/power-port-templates/',
 'power-ports': 'http://127.0.0.1:8000/api/dcim/power-ports/',
 'rack-groups': 'http://127.0.0.1:8000/api/dcim/rack-groups/',
 'rack-reservations': 'http://127.0.0.1:8000/api/dcim/rack-reservations/',
 'rack-roles': 'http://127.0.0.1:8000/api/dcim/rack-roles/',
 'rack-types': 'http://127.0.0.1:8000/api/dcim/rack-types/',
 'racks': 'http://127.0.0.1:8000/api/dcim/racks/',
 'rear-port-templates': 'http://127.0.0.1:8000/api/dcim/rear-port-templates/',
 'rear-ports': 'http://127.0.0.1:8000/api/dcim/rear-ports/',
 'regions': 'http://127.0.0.1:8000/api/dcim/regions/',
 'site-groups': 'http://127.0.0.1:8000/api/dcim/site-groups/',
 'sites': 'http://127.0.0.1:8000/api/dcim/sites/',
 'virtual-chassis': 'http://127.0.0.1:8000/api/dcim/virtual-chassis/',
 'virtual-device-contexts': 'http://127.0.0.1:8000/api/dcim/virtual-device-contexts/'}

"""
