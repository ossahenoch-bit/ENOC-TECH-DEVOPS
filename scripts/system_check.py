
import platform
import shutil
import socket
import sys

print("=" * 40)
print("       ENOC TECH - SYSTEM CHECK")
print("=" * 40)

print("Computer:", socket.gethostname())
print("Operating System:", platform.system())
print("OS Version:", platform.version())
print("Python Version:", sys.version.split()[0])

total, used, free = shutil.disk_usage("C:\\")

print("Disk Total:", round(total / (1024**3), 2), "GB")
print("Disk Used:", round(used / (1024**3), 2), "GB")
print("Disk Free:", round(free / (1024**3), 2), "GB")

print("=" * 40)
print("System check completed successfully.")
