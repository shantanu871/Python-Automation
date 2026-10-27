from napalm import get_network_driver

def napalm_connection(dev):
    """Func to open NAPALM
     Platform defined in my_devices is invalid, so we copy to new new variable so  original object is not modified..and we creat new device object in this code that doesnt affect device dict in      my_devices
     """

    device = dev.copy()
    platform = device.pop("platform")
    driver = get_network_driver(platform)
    conn = driver(**device)
    conn.open()
    return conn

"""
driver = get_network_driver(platform)
What it does: This is a factory function from the NAPALM library. It looks at your platform variable (for example, "junos" extracted from your device dictionary) and returns the Python class associated with that vendor.

Why it's powerful: It allows your code to be dynamic. If dev is a Juniper router, it loads the Juniper OS driver class. If you pass an Arista switch later, it automatically loads the Arista EOS driver class without changing the core logic.

2. conn = driver(**device)
What it does: Once you have the class reference stored in driver, this line instantiates that class by unpacking the remaining dictionary items (**device passes parameters like hostname, username, password, and optional_args as keyword arguments).

The Result: conn becomes an uninitialized connection object configured for that specific device.

"""
def create_backup(active_connection):
    backup = active_connection.get_config()
    #creat a filename
    filename = f"{active_connection.hostname}-running.txt"
    #f-string (f"..."): This is a modern, clean way to inject variables directly into text. conn.hostname: Grabs the hostname (or IP address) stored inside your connection object.
    with open(filename, "w") as f: # this with method with w is what is going to create actual file
        f.write(backup["running"])
    #you cannot pass conn.get_config() directly into f.write(), because of data types.
#
#Here is why it will fail:
#
#conn.get_config() returns a Python dictionary (which contains keys like "running", "startup", and "candidate").
#
#f.write() only accepts strings (plain text).
#
#If you try to pass a dictionary straight into f.write(), Python will crash with a TypeE.rror saying something like: TypeError: write() argument must be str, not dict.
# hence we need to know the key and adding "running" is imp
# we could write inline as-
# f.write(conn.get_config()["running"])<<<<<so backup not required


