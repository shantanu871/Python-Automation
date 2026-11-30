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
    print("Response JSON:")
    pprint(resp.json())



if __name__ == "__main__":
    main()
"""

Response JSON:
{'count': 1,
 'next': None,
 'previous': None,
 'results': [{'airflow': None,
              'asset_tag': None,
              'cluster': None,
              'comments': '',
              'config_context': {},
              'config_template': None,
              'console_port_count': 0,
              'console_server_port_count': 0,
              'cooling_intake_count': 0,
              'cooling_method': None,
              'cooling_outflow_count': 0,
              'created': '2026-11-30T19:58:00.312441Z',
              'custom_fields': {},
              'description': '',
              'device_bay_count': 0,
              'device_type': {'description': '',
                              'device_count': 1,
                              'display': 'MX480',
                              'id': 1,
                              'manufacturer': {'description': 'MX480',
                                               'display': 'Juniper',
                                               'id': 1,
                                               'name': 'Juniper',
                                               'slug': 'juniper',
                                               'url': 'http://127.0.0.1:8000/api/dcim/manufacturers/1/'},
                              'model': 'MX480',
                              'slug': 'mxMX480480',
                              'url': 'http://127.0.0.1:8000/api/dcim/device-types/1/'},
              'display': 'MX480-r183',
              'display_url': 'http://127.0.0.1:8000/dcim/devices/1/',
              'face': None,
              'front_port_count': 0,
              'id': 1,
              'interface_count': 0,
              'inventory_item_count': 0,
              'last_updated': '2026-11-30T19:58:00.312457Z',
              'latitude': None,
              'local_context_data': None,
              'location': None,
              'longitude': None,
              'module_bay_count': 0,
              'name': 'MX480-r183',
              'oob_ip': None,
              'owner': None,
              'parent_device': None,
              'platform': None,
              'position': None,
              'power_outlet_count': 0,
              'power_port_count': 0,
              'primary_ip': None,
              'primary_ip4': None,
              'primary_ip6': None,
              'rack': None,
              'rear_port_count': 0,
              'role': {'_depth': 0,
                       'description': '',
                       'device_count': 0,
                       'display': 'Lab Core',
                       'id': 1,
                       'name': 'Lab Core',
                       'slug': 'Lab_Core',
                       'url': 'http://127.0.0.1:8000/api/dcim/device-roles/1/',
                       'virtualmachine_count': 0},
              'serial': '',
              'site': {'description': '',
                       'display': 'Quincy',
                       'id': 1,
                       'name': 'Quincy',
                       'slug': 'Quincy',
                       'url': 'http://127.0.0.1:8000/api/dcim/sites/1/'},
              'status': {'label': 'Active', 'value': 'active'},
              'tags': [],
              'tenant': None,
              'url': 'http://127.0.0.1:8000/api/dcim/devices/1/',
              'vc_position': None,
              'vc_priority': None,
              'virtual_chassis': None}]}
(.venv) root@ubuntu:~/Python-Automation/Netbox-class11# ..

"""
