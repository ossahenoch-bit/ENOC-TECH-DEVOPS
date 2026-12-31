
import unittest
import os
import sys
import subprocess

# Ajouter le dossier scripts au chemin Python
sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "scripts")
    )
)


class TestENOC_TECH(unittest.TestCase):

    def setUp(self):
        self.project_dir = os.path.dirname(os.path.dirname(__file__))
        self.scripts_dir = os.path.join(self.project_dir, "scripts")
        self.reports_dir = os.path.join(self.project_dir, "reports")
        self.report_path = os.path.join(
            self.reports_dir, "system_report.txt"
        )

    def test_project_structure(self):
        self.assertTrue(os.path.isdir(self.scripts_dir))
        self.assertTrue(os.path.isdir(self.reports_dir))
        self.assertTrue(
            os.path.isfile(os.path.join(self.project_dir, "README.md"))
        )

    def test_scripts_exist(self):
        expected_scripts = [
            "system_check.py",
            "disk_monitor.py",
            "network_check.py",
            "system_report.py",
            "run_all.py"
        ]

        for script in expected_scripts:
            with self.subTest(script=script):
                self.assertTrue(
                    os.path.isfile(os.path.join(self.scripts_dir, script))
                )

    def test_system_check_execution(self):
        script_path = os.path.join(self.scripts_dir, "system_check.py")

        result = subprocess.run(
            [sys.executable, script_path],
            capture_output=True,
            text=True
        )

        self.assertEqual(result.returncode, 0)
        self.assertIn(
            "System check completed successfully.",
            result.stdout
        )

    def test_disk_monitor_execution(self):
        script_path = os.path.join(self.scripts_dir, "disk_monitor.py")

        result = subprocess.run(
            [sys.executable, script_path],
            capture_output=True,
            text=True
        )

        self.assertEqual(result.returncode, 0)
        self.assertIn("Total space:", result.stdout)
        self.assertIn("Free space:", result.stdout)
        self.assertIn("STATUS:", result.stdout)

    def test_network_check_execution(self):
        script_path = os.path.join(self.scripts_dir, "network_check.py")

        result = subprocess.run(
            [sys.executable, script_path],
            capture_output=True,
            text=True
        )

        self.assertEqual(result.returncode, 0)
        self.assertIn("NETWORK CHECK", result.stdout)
        self.assertIn("DNS:", result.stdout)
        self.assertIn("INTERNET:", result.stdout)

    def test_system_report_execution(self):
        script_path = os.path.join(self.scripts_dir, "system_report.py")

        result = subprocess.run(
            [sys.executable, script_path],
            capture_output=True,
            text=True,
            cwd=self.project_dir
        )

        self.assertEqual(result.returncode, 0)
        self.assertIn("SYSTEM REPORT", result.stdout)
        self.assertIn("FINAL STATUS", result.stdout)

        self.assertTrue(os.path.isfile(self.report_path))

        with open(self.report_path, "r", encoding="utf-8") as report:
            content = report.read()

        self.assertIn("SYSTEM INFORMATION", content)
        self.assertIn("DISK MONITORING", content)
        self.assertIn("NETWORK DIAGNOSTICS", content)
        self.assertIn("FINAL STATUS", content)

    def test_run_all_execution(self):
        script_path = os.path.join(self.scripts_dir, "run_all.py")

        result = subprocess.run(
            [sys.executable, script_path],
            capture_output=True,
            text=True,
            cwd=self.project_dir
        )

        self.assertEqual(result.returncode, 0)

        expected_tools = [
            "system_check.py: SUCCESS",
            "disk_monitor.py: SUCCESS",
            "network_check.py: SUCCESS",
            "system_report.py: SUCCESS"
        ]

        for tool in expected_tools:
            with self.subTest(tool=tool):
                self.assertIn(tool, result.stdout)

        self.assertIn(
            "ENOC TECH: ALL SYSTEMS OPERATIONAL",
            result.stdout
        )

        log_path = os.path.join(self.reports_dir, "enoc_tech.log")
        self.assertTrue(os.path.isfile(log_path))


if __name__ == "__main__":
    unittest.main()
