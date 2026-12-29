
import unittest
import os
import sys

# Ajouter le dossier scripts au chemin Python
sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "scripts")
    )
)

class TestENOC_TECH(unittest.TestCase):
    def test_project_structure(self):
        project_dir = os.path.dirname(os.path.dirname(__file__))

        self.assertTrue(os.path.isdir(os.path.join(project_dir, "scripts")))
        self.assertTrue(os.path.isdir(os.path.join(project_dir, "reports")))
        self.assertTrue(os.path.isfile(os.path.join(project_dir, "README.md")))

    def test_scripts_exist(self):
        scripts_dir = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "scripts"
        )

        expected_scripts = [
            "system_check.py",
            "disk_monitor.py",
            "network_check.py",
            "system_report.py",
            "run_all.py"
        ]

        for script in expected_scripts:
            with self.subTest(script=script):
                self.assertTrue(os.path.isfile(os.path.join(scripts_dir, script)))


if __name__ == "__main__":
    unittest.main()
