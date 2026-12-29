
import subprocess
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = PROJECT_DIR / "scripts"

TOOLS = [
    "system_check.py",
    "disk_monitor.py",
    "network_check.py",
    "system_report.py"
]

print("=" * 50)
print("       ENOC TECH - SYSTEM MANAGEMENT")
print("=" * 50)

results = []

for tool in TOOLS:
    print(f"\n>>> Executing {tool}")

    script_path = SCRIPTS_DIR / tool

    result = subprocess.run(
        [sys.executable, str(script_path)],
        cwd=PROJECT_DIR
    )

    status = "SUCCESS" if result.returncode == 0 else "FAILED"
    results.append((tool, status))

print("\n" + "=" * 50)
print("              EXECUTION SUMMARY")
print("=" * 50)

for tool, status in results:
    print(f"{tool}: {status}")

if all(status == "SUCCESS" for _, status in results):
    print("\nENOC TECH: ALL SYSTEMS OPERATIONAL")
else:
    print("\nENOC TECH: SOME TOOLS FAILED")

print("=" * 50)

sys.exit(
    0 if all(status == "SUCCESS" for _, status in results) else 1
)
