"""
1. HTTP GET Method Basics
Purpose: Retrieves/reads data from a resource without modifying server state (safe and idempotent).

In curl: curl -L -s -H "Authorization: Bearer $NB_TOKEN" [http://127.0.0.1:8000/api/](http://127.0.0.1:8000/api/) --insecure | jq

-L: Follow HTTP redirects.

-s: Silent mode (hide progress meter).

-H: Attach a custom request header.

--insecure: Skip TLS certificate verification (for self-signed/dev certs; note that your local Docker NetBox is plain [http://127.0.0.1:8000](http://127.0.0.1:8000)).

| jq: Pretty-print JSON output in the shell.

In Python requests: resp = requests.get(BASE_URL, headers=http_headers, verify=False)

verify=False disables TLS verification; requests.packages.urllib3.disable_warnings(category=InsecureRequestWarning) suppresses the resulting warning when hitting HTTPS.

2. HTTP Message & Response Structure
An HTTP response arrives on the wire in strict order:

Status Line: Protocol version, status code, and reason phrase (e.g., HTTP/1.1 200 OK).

Response Headers: Name: Value metadata lines describing the response.

Blank Line (\r\n): Separates headers from the body.

Response Body: Payload (JSON, HTML, text, or empty on codes like 204).
"""


"""
2a. Using the Python requests library, perform an HTTP GET on the base URL of
the NetBox server. Ensure that you are not verifying the SSL certificate.
Print the HTTP status code, the response text, the JSON response, and the
HTTP response headers.
"""

import os #Standard library module for interacting with the operating system. In your script, you use os.environ["NB_TOKEN"] to read your NetBox v2 API token from the shell environment inst#ead of hardcoding secrets in the code.
from pprint import pprint 
import requests #Imports the third-party HTTP client library (requests.get(), requests.post(), etc.) and returns a Response object (status_code, text, json(), headers).
from urllib3.exceptions import InsecureRequestWarning #Imports the specific warning class that urllib3 (which requests uses under the hood) raises when verify=False skips TLS certificate va
# Suppress SSL certificate warnings when verify=False is used on HTTPS endpoints
requests.packages.urllib3.disable_warnings(category=InsecureRequestWarning)

BASE_URL = "http://127.0.0.1:8000/api/"


def main():
    # Read the v2 API token exported in the shell environment
    token = os.environ["NB_TOKEN"]

    # Attach Bearer token and request JSON back from NetBox
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/json",
    }
"""
both Authorization and Accept are standard, well-known HTTP header names defined in HTTP RFC specifications, not custom keys invented by NetBox.

How NetBox & HTTP Use Them
Authorization (handled by NetBox / Django REST Framework)

What it is: A standard HTTP header for sending credentials to the server.

How NetBox reads it: NetBox's API authentication layer checks Authorization for schemes like Bearer <token> (v2 API tokens) or Token <token> (legacy v1 style) to decide who you are and whether you have permission (200 vs. 401/403).

Why KB didn't need it on netbox.lasthop.io: That lab endpoint permitted unauthenticated GET access to /api/, whereas your local NetBox v4 instance requires a valid token.

Accept (handled by the web/API framework, like Django REST Framework)

What it is: A standard HTTP header where the client states which response media types it prefers (for example, application/json).

How NetBox uses it: Content negotiation inspects Accept to pick the response format (application/json by default on /api/). Even if you omit Accept, requests sends a default Accept header and NetBox still returns JSON on API endpoints unless you explicitly ask for another supported format.

Key Takeaway
Authorization and Accept are universal HTTP headers across REST APIs, web servers, and curl/requests.

NetBox doesn't require you to invent custom header names just to do a basic GET—it reads standard HTTP headers and ignores extra ones it doesn't care about.

hat dictionary creates a Python dict of HTTP request headers that requests.get(..., headers=headers) sends along with your GET request to NetBox:

Authorization": f"Bearer {token}" — Uses an f-string to insert your token value (nbt_... from NB_TOKEN) into a Bearer token header so NetBox authenticates your request instead of rejecting it with 403.

Accept: "application/json" — Tells NetBox that your client wants the response body formatted as JSON.

When you run requests.get(BASE_URL, headers=headers, verify=False), requests includes both of those lines in the outgoing HTTP request headers before NetBox sends back the response.

"""
    resp = requests.get(BASE_URL, headers=headers, verify=False)

    print()
    print(f"Response code: {resp.status_code}")

    print()
    print("Response Text:")
    pprint(resp.text)

    print()
    print("Response JSON:")
    pprint(resp.json())

    print()
    print("Response Headers:")
    pprint(dict(resp.headers))
    print()


if __name__ == "__main__":
    main()

"""
Response code: 200

Response Text:
'{"circuits":"http://127.0.0.1:8000/api/circuits/","core":"http://127.0.0.1:8000/api/core/","dcim":"http://127.0.0.1:8000/api/dcim/","extras":"http://127.0.0.1:8000/api/extras/","ipam":"http://127.0.0.1:8000/api/ipam/","plugins":"http://127.0.0.1:8000/api/plugins/","status":"http://127.0.0.1:8000/api/status/","tenancy":"http://127.0.0.1:8000/api/tenancy/","users":"http://127.0.0.1:8000/api/users/","virtualization":"http://127.0.0.1:8000/api/virtualization/","vpn":"http://127.0.0.1:8000/api/vpn/","wireless":"http://127.0.0.1:8000/api/wireless/"}'

Response JSON:
{'circuits': 'http://127.0.0.1:8000/api/circuits/',
 'core': 'http://127.0.0.1:8000/api/core/',
 'dcim': 'http://127.0.0.1:8000/api/dcim/',
 'extras': 'http://127.0.0.1:8000/api/extras/',
 'ipam': 'http://127.0.0.1:8000/api/ipam/',
 'plugins': 'http://127.0.0.1:8000/api/plugins/',
 'status': 'http://127.0.0.1:8000/api/status/',
 'tenancy': 'http://127.0.0.1:8000/api/tenancy/',
 'users': 'http://127.0.0.1:8000/api/users/',
 'virtualization': 'http://127.0.0.1:8000/api/virtualization/',
 'vpn': 'http://127.0.0.1:8000/api/vpn/',
 'wireless': 'http://127.0.0.1:8000/api/wireless/'}

Response Headers:
{'allow': 'GET, HEAD, OPTIONS',
 'api-version': '4.7',
 'content-language': 'en',
 'content-length': '549',
 'content-type': 'application/json',
 'cross-origin-opener-policy': 'same-origin',
 'date': 'Mon, 23 Nov 2026 02:40:57 GMT',
 'referrer-policy': 'same-origin',
 'server': 'granian',
 'vary': 'HX-Request, Accept-Language, Cookie, origin',
 'x-content-type-options': 'nosniff',
 'x-frame-options': 'SAMEORIGIN',
 'x-request-id': '51b36d00-66df-451d-b8c3-59d35506d770'}

root@ubuntu:~/Python-Automation/Netbox-class10# .....


Yes—spot on. Instead of typing curl commands in your Ubuntu terminal and piping to jq, your Python script (exercise2a.py) acts as the HTTP client and talks to NetBox's REST API directly through requests.get(...).

Why This Shift Matters in Automation
curl is great for quick checks: Fast for testing a URL, checking auth, or inspecting a one-off response in the shell.

Python requests is built for automation: Once resp = requests.get(...) returns, you already have the live Response object in Python—so you can check resp.status_code, parse data = resp.json(), loop through devices or IP prefixes, validate fields, or push data into another tool or template.

You're doing the exact same underlying HTTP GET to [http://127.0.0.1:8000/api/](http://127.0.0.1:8000/api/) with your NB_TOKEN Bearer header—just wrapped in reusable Python code instead of a one-line shell command.


"""

