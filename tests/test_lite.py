import subprocess, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import vault_audit_lite


class TestObsidianLite(unittest.TestCase):
    def test_help_and_audit(self) -> None:
        res = subprocess.run([sys.executable, str(ROOT / "vault_audit_lite.py"), "--help"], capture_output=True, text=True, check=False)
        self.assertEqual(res.returncode, 0, res.stderr)
        n, broken, _ = vault_audit_lite.audit(ROOT / "sample_vault")
        self.assertEqual(n, 2)
        self.assertGreaterEqual(len(broken), 1)


if __name__ == "__main__":
    unittest.main()
