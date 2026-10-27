"""
 3. NAPALM Config Merge

3a. Using your existing functions and the my_devices.py file, create a NAPALM connection to both cisco3 and arista1.

3b. Create two new text files `arista1.lasthop.io-loopbacks` and `cisco3.lasthop.io-loopbacks`. In each of these files, create two new loopback interfaces with a description. Your files should be similar to the following:
interface loopback100
  description loopback100
!
interface loopback101
  description loopback101

For both cisco3 and arista1, use the load_merge_candidate() method to stage the candidate configuration. In other words, use load_merge_candidate()
and your loopback configuration file to stage a configuration change. Use the NAPALM compare_config() method to print out the pending differences
 (i.e. the differences between the running configuration and the candidate configuration).

3c. Commit the pending changes to each device, and check the diff once again (after the commit_config).

"""
from my_devices_dns import network_devices
from my_functions import napalm_connection

if __name__ == "__main__":
    connections = []
    for device in network_devices:
        conn = napalm_connection(device)
        connections.append(conn)


# The `connections` list stores **NAPALM connection objects** (the active driver instances for each device), **not** just hostnames or strings.
#
#Here is how you can tell what is inside `connections`:
#
#1. **Where it comes from:** In your first loop, `conn = open_napalm_connection(device)` calls a function that instantiates the vendor driver (like the Junos driver) and runs `conn.open()`. That returns an active connection object.
#2. **How it is used:** In your second loop, you call methods directly on `conn`:
#* `conn.load_merge_candidate(...)` is a NAPALM method used to stage configuration changes on that specific device.
#* `conn.hostname` (or a similar property/attribute) is accessed to grab the device's name for formatting the filename string (`"{}-loopbacks"format(conn.hostname)`).
#
#
#
#If `connections` only held strings or hostnames, calling `conn.load_merge_candidate()` would crash with an `AttributeError` because a string doesn't have a configuration-loading method.
#
#Think of `connections` as a **list of active network sessions/controllers**, where each item in the list is a fully initialized object holding the open connection to a specific router or switch.
    for conn in connections:
        print("\n\n")
        print("-" *20)
        print("Loading file for hostname:", conn.hostname)
        conn.load_merge_candidate(filename="{}-loopbacks".format(conn.hostname))
        print("Diff before committing for device {}".format(conn.hostname))
        diff = conn.compare_config()
        print(">" *10)
        print(diff)
        print(">" *10)

        if diff: #Conditional Commit: if diff: checks if there are actual changes to apply. If changes exist, conn.commit_config() pushes them live
            conn.commit_config()
        print("\n Diff after committing for device {}".format(conn.hostname))
        print(">" *10)
        print(conn.compare_config())
        print(">" *10)
        conn.close()
    print("\n\n")

"""
(.venv) root@ubuntu:~/Python-Automation/class9# python ex3_napalm_merge.py
Password:



--------------------
Loading file for hostname: simba.ultralab.juniper.net
Diff before committing for device simba.ultralab.juniper.net
>>>>>>>>>>
[edit interfaces]
+   lo0 {
+       unit 0 {
+           family inet {
+               address 192.168.1.1/32;
+           }
+       }
+   }
>>>>>>>>>>

 Diff after committing for device simba.ultralab.juniper.net
>>>>>>>>>>

>>>>>>>>>>

"""
