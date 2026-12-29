
import platform
import shutil
import socket
import sys
import urllib.request
from datetime import datetime
from pathlib import Path

# ENOC TECH - SYSTEM REPORT

report = []

def add(text):
    report.append(text)
    print(text)

add("=" * 50)
add("          ENOC TECH - SYSTEM REPORT")
add("=" * 50)

# SYSTEM INFORMATION
add("\n--- SYSTEM INFORMATION ---")
add(f"Date: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
add(f"Computer: {socket.gethostname()}")
add(f"Operating System: {platform.system()}")
add(f"OS Version: {platform.version()}")
add(f"Python Version: {sys.version.split()[0]}")

# DISK MONITORING
add("\n--- DISK MONITORING ---")

disk_path = "C:\\" if platform.system() == "Windows" else "/"
total, used, free = shutil.disk_usage(disk_path)
free_percent = (free / total) * 100

add(f"Total: {total / (1024**3):.2f} GB")
add(f"Used: {used / (1024**3):.2f} GB")
add(f"Free: {free / (1024**3):.2f} GB")

disk_status = "HEALTHY" if free_percent >= 20 else "WARNING"
add(f"Disk Status: {disk_status}")
add(f"Free Space: {free_percent:.2f}%")

# DNS CHECK
add("\n--- NETWORK DIAGNOSTICS ---")

try:
    ip = socket.gethostbyname("google.com")
    dns_status = "SUCCESS"
    add(f"DNS: {dns_status} - {ip}")
except socket.gaierror:
    dns_status = "FAILED"
    add(f"DNS: {dns_status}")

# INTERNET CHECK
try:
    urllib.request.urlopen(
        "https://www.google.com", timeout=5
    )
    internet_status = "CONNECTED"
except Exception:
    internet_status = "NOT AVAILABLE"

add(f"INTERNET: {internet_status}")

# FINAL STATUS
add("\n--- FINAL STATUS ---")

if disk_status == "HEALTHY" and dns_status == "SUCCESS" and internet_status == "CONNECTED":
    overall_status = "HEALTHY"
else:
    overall_status = "WARNING"

add(f"System Status: {overall_status}")
add("=" * 50)
add("REPORT COMPLETED")

# SAVE REPORT
report_dir = Path("reports")
report_dir.mkdir(exist_ok=True)

report_file = report_dir / "system_report.txt"
report_file.write_text("\n".join(report), encoding="utf-8")

print(f"\nReport saved successfully: {report_file}")