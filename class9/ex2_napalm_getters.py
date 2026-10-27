"""

2. NAPALM Getters

2a. Create a new file named "my_functions.py" that will store a set of reusable functions. Move the "open_napalm_connection" function from exercise1 into this Python file.
 Import the network devices once again from my_devices.py and create a list of connection objects (once again with connections to both cisco3 and arista1).

2b. Pretty print the arp table for each of these devices. Gather this information using the appropriate NAPALM Getter.

2c. Attempt to use the get_ntp_peers() method against both of the devices. Does this method work? Your code should gracefully handle any exceptions that occur. In other words, an exception that occurs due to this get_ntp_peers() method, should not cause the program to crash.

2d. Create another function in "my_functions.py". This function should be named "create_backup" and should accept a NAPALM connection object as an argument. Using the NAPALM get_config() method, the function should retrieve and write the current running configuration to a file. The filename should be unique for each device. In other words, "cisco3" and "arista1" should each have a separate file that stores their running configuration. Note, get_config() returns a dictionary where the running-config is referenced using the "running" key. Call this function as part of your main exercise2 and ensure that the configurations from both cisco3 and arista1 are backed up properly.

"""

from pprint import pprint
from my_devices import network_devices
from my_functions import napalm_connection, create_backup

if __name__ == "__main__":
    connections = []
    for device in network_devices:
        conn = napalm_connection(device)
        connections.append(conn)
    print("*" *30)
    

    print("PRETTY PRINT ARP USING GETTER")
    print("\n\n")
    for session in connections:
        print("-" *16)
        pprint(session.get_arp_table())
        print("-" *16)
    print("*" *30)


    print("Execption handling for NTP peers")
    print("\n\n")
    for session in connections:
        print("-" *16)
        try:
            pprint(session.get_ntp_peers())
        except NotImplementedError:
            print("NTP peers not implemented for device {}".format(session.platform))
        print("*" *30)
"""
format(...)
What it is: A built-in string method in Python used to insert variables or values into a string template. It looks at the string to the left of the dot and fills its {} placeholders with whatever you pass inside its parentheses.

4. session.platform
What it is: The value being passed into the .format() method.

session: Represents your active NAPALM connection object.

.platform: An attribute belonging to that object that stores the vendor type as a string (for example, "junos").
"""
for conn in connections:
    create_backup(conn)
    conn.close()
print("\n" *5)

"""
(.venv) root@ubuntu:~/Python-Automation/class9# python ex2_napalm_getters.py
Password:
******************************
PRETTY PRINT ARP USING GETTER



----------------
[{'age': 450.0,
  'interface': 'me0.0',
  'ip': '10.85.173.129',
  'mac': '00:00:5E:00:01:06'},
 {'age': 1315.0,
  'interface': 'me0.0',
  'ip': '10.85.173.130',
  'mac': 'D8:B1:22:0A:6E:00'},
 {'age': 1223.0,
  'interface': 'me0.0',
  'ip': '10.85.173.131',
  'mac': '0C:86:10:7B:A2:00'},
 {'age': 890.0,
  'interface': 'me0.0',
  'ip': '10.85.173.152',
  'mac': '00:A0:A5:7E:E5:5D'},
 {'age': 961.0,
  'interface': 'me0.0',
  'ip': '10.85.173.172',
  'mac': '20:D8:0B:04:5A:00'},
 {'age': 1378.0,
  'interface': 'me0.0',
  'ip': '10.85.173.194',
  'mac': '00:A0:A5:7C:8C:A3'},
 {'age': 851.0,
  'interface': 'me0.0',
  'ip': '10.85.173.195',
  'mac': '00:A0:A5:72:0D:8E'},
 {'age': 1243.0,
  'interface': 'me0.0',
  'ip': '10.85.173.219',
  'mac': 'E4:5D:37:29:C2:80'},
 {'age': 1268.0,
  'interface': 'me0.0',
  'ip': '10.85.173.227',
  'mac': '1C:9C:8C:DA:65:00'},
 {'age': 1208.0,
  'interface': 'me0.0',
  'ip': '10.85.173.228',
  'mac': '1C:9C:8C:D9:35:00'},
 {'age': 1026.0,
  'interface': 'me0.0',
  'ip': '10.85.173.233',
  'mac': '1C:9C:8C:DA:B5:00'},
 {'age': 1445.0,
  'interface': 'me0.0',
  'ip': '10.85.173.234',
  'mac': '1C:9C:8C:DA:25:00'}]
----------------
******************************
Execption handling for NTP peers



----------------
{}
******************************






(.venv) root@ubuntu:~/Python-Automation/class9# ^C
(.venv) root@ubuntu:~/Python-Automation/class9# ls
10.85.173.163-running.txt  ex1_napalm_conn.py  ex2_napalm_getters.py  my_devices.py  my_functions.py  __pycache__
(.venv) root@ubuntu:~/Python-Automation/class9#
"""



