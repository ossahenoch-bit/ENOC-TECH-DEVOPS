
import platform
import shutil

print("=== ENOC TECH - DISK MONITOR ===")

disk_path = "C:\\" if platform.system() == "Windows" else "/"

total, used, free = shutil.disk_usage(disk_path)

free_percent = (free / total) * 100

print(f"Total space: {total / (1024**3):.2f} GB")
print(f"Used space: {used / (1024**3):.2f} GB")
print(f"Free space: {free / (1024**3):.2f} GB")
print(f"Free percentage: {free_percent:.2f}%")

if free_percent >= 20:
    print("STATUS: Disk space is healthy.")
else:
    print("STATUS: WARNING - Low disk space.")
