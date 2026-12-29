##week00

print("====System Information====")

import platform
import socket
from datetime import datetime
import os

# Get System Information

host = socket.gethostname()

os_system = platform.node()

operating_system = platform.system()

os_version = platform.release()

python_version = platform.python_version()

current_time = datetime.now()

print("hostname :" , host)
print("OS-system :" ,os_system)
print("os-release :", operating_system)
print("os-version :" , os_version)
print("python-version :", python_version)
print("Date and Time :", current_time)
