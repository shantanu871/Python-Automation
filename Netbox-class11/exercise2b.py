import os
from pprint import pprint
import requests
from urllib3.exceptions import InsecureRequestWarning

requests.packages.urllib3.disable_warnings(category=InsecureRequestWarning)

# Constants
BASE_URL = "http://127.0.0.1:8000/api/"


def main():
    token = os.environ["NB_TOKEN"]

    # Construct request headers step-by-step using key assignment
    http_headers = {}
    http_headers["accept"] = "application/json"
    http_headers["Authorization"] = f"Bearer {token}"

    # Get top level endpoints
    resp = requests.get(BASE_URL, headers=http_headers, verify=False)

    print()
    print(f"Response Code: {resp.status_code}")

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
rom a pure wire-level standpoint, 2a and 2b do the exact same thing—so why does Kirk Byers split them into two separate exercises?

1. Teaching Two Ways to Build Dictionaries in Python
Exercise 2a (dict literal): Shows the concise way to construct a header dictionary when all keys and values are already known upfront (headers = {"Authorization": ..., "Accept": ...}).

Exercise 2b ({} + key assignment): Forces you to initialize an empty dictionary and assign keys one by one (http_headers = {}, http_headers["accept"] = "application/json"). In real automation scripts, you frequently start with an empty dict and add or mutate headers dynamically based on conditions (for example, adding Authorization only when a token is present, or adding Content-Type only on POST/PATCH).

2. Building Muscle Memory Around Request Headers
In 2a, it is easy to treat requests.get(url, verify=False) as magic and skip touching request headers altogether.

2b deliberately makes you construct and pass a headers dict into requests.get() so you get comfortable controlling what your client sends—especially important in NetBox v4 where Authorization: Bearer <token> is required on protected endpoints.

3. Stepping-Stone in the Lab Progression
Exercises 2a and 2b establish the baseline GET + Response inspection pattern (status_code, text, json(), headers).

Once that pattern is solid, later exercises build on the exact same headers structure to query specific resources (like /api/dcim/devices/), filter results, parse nested JSON fields, and eventually send POST/PATCH/DELETE requests.
"""
