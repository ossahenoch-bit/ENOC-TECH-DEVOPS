
import shutil

disk = "C:\\"

total, used, free = shutil.disk_usage(disk)

free_percent = (free / total) * 100

print("=== ENOC TECH - DISK MONITOR ===")
print(f"Total space: {total / (1024**3):.2f} GB")
print(f"Used space: {used / (1024**3):.2f} GB")
print(f"Free space: {free / (1024**3):.2f} GB")
print(f"Free percentage: {free_percent:.2f}%")

if free_percent < 20:
    print("WARNING: Low disk space!")
else:
    print("STATUS: Disk space is healthy.")