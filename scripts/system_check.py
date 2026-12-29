
import platform
import shutil
import socket
import sys

print("=" * 40)
print("       ENOC TECH - SYSTEM CHECK")
print("=" * 40)

print(f"Computer: {socket.gethostname()}")
print(f"Operating System: {platform.system()}")
print(f"OS Version: {platform.version()}")
print(f"Python Version: {sys.version.split()[0]}")

disk_path = "C:\\" if platform.system() == "Windows" else "/"

total, used, free = shutil.disk_usage(disk_path)

print(f"Disk Total: {total / (1024**3):.2f} GB")
print(f"Disk Used: {used / (1024**3):.2f} GB")
print(f"Disk Free: {free / (1024**3):.2f} GB")

print("=" * 40)
print("System check completed successfully.")
