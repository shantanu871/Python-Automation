import os
from getpass import getpass

username = os.getenv("MX_USERNAME", "root")
password = os.getenv("MX_PASSWORD") or os.getenv("PYNET_PASSWORD") or getpass()

mx1 = {
    "hostname": "10.85.172.36",
    "username": "root",
    "password": "Juniper",
    "platform": "junos",
    # Uncomment or adjust if NETCONF is listening on a custom port (default is 830)
    # "optional_args": {"port": 830},
}

network_devices = [mx1]
