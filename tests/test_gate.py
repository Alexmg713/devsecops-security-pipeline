import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

BASE = Path(__file__).resolve().parents[1]
FIXTURES = BASE / "tests" / "fixtures"


class DastTests(unittest.TestCase):
    def run_report(self, report):
        return subprocess.run([sys.executable, str(BASE / "dast/security-check.py"), str(report)], capture_output=True, text=True)

    def test_low(self):
        self.assertEqual(self.run_report(FIXTURES / "low.json").returncode, 0)

    def test_medium(self):
        self.assertEqual(self.run_report(FIXTURES / "medium.json").returncode, 10)

    def test_missing(self):
        self.assertEqual(self.run_report(FIXTURES / "missing.json").returncode, 1)

    def test_empty_and_malformed(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "report.json"
            for report in ({"site": []}, {"site": [{"alerts": []}]}, {"site": [{"alerts": [{"riskcode": "9", "alert": "Invalid"}]}]}):
                path.write_text(json.dumps(report))
                self.assertEqual(self.run_report(path).returncode, 1)
            path.write_text("invalid json")
            self.assertEqual(self.run_report(path).returncode, 1)


class IntegrationTests(unittest.TestCase):
    """Mocks scanner exit codes, not scanner efficacy."""
    def test_aggregate(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            repo = tmp / "repo"
            shutil.copytree(
    BASE,
    repo,
    symlinks=True,
    ignore=shutil.ignore_patterns(
        ".git",
        "__pycache__",
        ".venv",
        "rootfs",
        "reports"
    )
)
            subprocess.run(["git", "init", "-q", str(repo)], check=True)
            mock = tmp / "bin"
            mock.mkdir()
            for name in ("gitleaks", "semgrep", "trivy", "docker"):
                p = mock / name
                p.write_text("#!/bin/sh\nexit 0\n")
                p.chmod(0o755)
            sudo_mock = mock / "sudo"
            sudo_mock.write_text("#!/bin/sh\nexit 125\n")
            sudo_mock.chmod(0o755)
            env = dict(os.environ, PATH=str(mock) + os.pathsep + os.environ["PATH"])
            fake_home = tmp / "home"
            semgrep_dir = fake_home / "DevSecOps-Lab/semgrep-env/bin"
            semgrep_dir.mkdir(parents=True)
            env["HOME"] = str(fake_home)
            semgrep_mock = semgrep_dir / "semgrep"
            semgrep_mock.symlink_to(mock / "semgrep")
            gate = ["bash", str(repo / "security-gate.sh")]
            approved = subprocess.run(gate + ["--report", str(FIXTURES / "low.json"), "--image", "example:local"], env=env, capture_output=True, text=True, timeout=30)
            self.assertEqual(approved.returncode, 1, approved.stdout + approved.stderr)
            self.assertIn("[OK] DAST", approved.stdout)
            self.assertIn("[ERROR] CONTENEDORES", approved.stdout)
            blocked = subprocess.run(gate + ["--report", str(FIXTURES / "medium.json"), "--image", "example:local"], env=env, capture_output=True, text=True, timeout=30)
            self.assertEqual(blocked.returncode, 1)
            self.assertIn("[FAIL] DAST", blocked.stdout)
            self.assertIn("[ERROR] CONTENEDORES", blocked.stdout)
            (mock / "semgrep").write_text("#!/bin/sh\nexit 7\n")
            failed = subprocess.run(gate + ["--report", str(FIXTURES / "low.json"), "--image", "example:local"], env=env, capture_output=True, text=True, timeout=30)
            self.assertEqual(failed.returncode, 1)
            self.assertIn("[ERROR] SAST", failed.stdout)
            self.assertIn("[ERROR] CONTENEDORES", failed.stdout)

class SummaryTests(unittest.TestCase):
    def test_all_pass(self):
        with tempfile.TemporaryDirectory() as tmp:
            report = Path(tmp) / "results.csv"
            controls = [
                "PRUEBAS", "SECRETOS", "SAST", "SCA",
                "IaC", "DAST", "CONTENEDORES"
            ]

            report.write_text(
                "control,estado,codigo_salida,duracion_segundos\n"
                + "".join(f"{c},PASS,0,1\n" for c in controls)
            )

            result = subprocess.run(
                [sys.executable,
                 str(BASE / "diagnostics/summary.py"),
                 str(report), "--full"],
                capture_output=True,
                text=True,
                timeout=10
            )

            self.assertEqual(result.returncode, 0)
            self.assertIn("PASS: 8", result.stdout)

if __name__ == "__main__":
    unittest.main()
