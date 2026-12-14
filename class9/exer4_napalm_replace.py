"""
Step 4a: Define your device

What we do: Ensure your Juniper device (simba) is properly defined in your inventory file (my_devices.py) so your Python scripts know how to connect to it.

Step 4b: Write a checkpoint function

What we do: Create a reusable function in my_functions.py called create_checkpoint(). This function pulls the current configuration from your device via NAPALM and saves it locally as a baseline text file (your checkpoint).

Step 4c: Modify the checkpoint file

What we do: Take that saved checkpoint file, copy it, and manually edit the copy (for example, adding a loopback interface) so it represents a "future" desired state of the device.

Step 4d: Test the replace workflow in a script

What we do: Write a Python script that loads your modified file as a replacement candidate, checks the diff (compare_config), and then safely throws it away (discard_config) without actually committing it to the live device.
"""

