
import socket
import urllib.request

print("=== ENOC TECH - NETWORK CHECK ===")

# Test DNS
try:
    ip = socket.gethostbyname("google.com")
    print(f"DNS: SUCCESS - Google IP: {ip}")
except socket.gaierror:
    print("DNS: FAILED")

# Test Internet
try:
    urllib.request.urlopen("https://www.google.com", timeout=5)
    print("INTERNET: CONNECTED")
except Exception:
    print("INTERNET: NOT AVAILABLE")

print("=== CHECK COMPLETED ===")
