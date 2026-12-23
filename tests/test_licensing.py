"""Check distribution terms separately from the methodological tests."""
import hashlib
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Licensing(unittest.TestCase):
    def test_distribution(self):
        for name, digest in (
            ("CC-BY-4.0.txt", "9ba9550ad48438d0836ddab3da480b3b69ffa0aac7b7878b5a0039e7ab429411"),
            ("MIT.txt", "b9a855ed549c47658c70a10e002328ec2a171a306502b2750dc5d8513706d045"),
        ):
            data = (ROOT / "LICENSES" / name).read_bytes()
            self.assertEqual(hashlib.sha256(data).hexdigest(), digest, name)
        for name in ("README.md", "LICENSE.md"):
            text = (ROOT / name).read_text(encoding="utf-8")
            for term in ("LICENSES/CC-BY-4.0.txt", "LICENSES/MIT.txt", "NOTICE.md",
                         "All rights reserved", "third-party"):
                self.assertIn(term, text)
        self.assertTrue((ROOT / "NOTICE.md").is_file())
