
import subprocess
import sys
import logging
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = PROJECT_DIR / "scripts"
REPORTS_DIR = PROJECT_DIR / "reports"
LOG_FILE = REPORTS_DIR / "enoc_tech.log"

# Create reports directory if it does not exist
REPORTS_DIR.mkdir(parents=True, exist_ok=True)

# Configure logging
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

logger = logging.getLogger("ENOC_TECH")

TOOLS = [
    "system_check.py",
    "disk_monitor.py",
    "network_check.py",
    "system_report.py"
]

print("=" * 50)
print("       ENOC TECH - SYSTEM MANAGEMENT")
print("=" * 50)

logger.info("===== ENOC TECH EXECUTION STARTED =====")

results = []

for tool in TOOLS:
    print(f"\n>>> Executing {tool}")
    logger.info("Starting %s", tool)

    script_path = SCRIPTS_DIR / tool

    try:
        result = subprocess.run(
            [sys.executable, str(script_path)],
            cwd=PROJECT_DIR
        )

        status = "SUCCESS" if result.returncode == 0 else "FAILED"
        results.append((tool, status))

        if status == "SUCCESS":
            logger.info("%s completed successfully", tool)
        else:
            logger.error(
                "%s failed with exit code %s",
                tool,
                result.returncode
            )

    except OSError:
        status = "FAILED"
        results.append((tool, status))
        logger.exception("Could not execute %s", tool)

print("\n" + "=" * 50)
print("              EXECUTION SUMMARY")
print("=" * 50)

for tool, status in results:
    print(f"{tool}: {status}")

if all(status == "SUCCESS" for _, status in results):
    print("\nENOC TECH: ALL SYSTEMS OPERATIONAL")
    logger.info("All tools executed successfully")
else:
    print("\nENOC TECH: SOME TOOLS FAILED")
    logger.warning("One or more tools failed")

print("=" * 50)

logger.info("===== ENOC TECH EXECUTION FINISHED =====")

sys.exit(
    0 if all(status == "SUCCESS" for _, status in results) else 1
)
