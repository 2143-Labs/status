"""State of the tunnel hops an existing metric can prove (scripts/estate_snapshot.py)."""
import sys
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import estate_snapshot as es  # noqa: E402


class HopState(unittest.TestCase):
    def test_hop_up_keys_are_today_hops(self):
        today = {h[0] for h in es.TOPO["hops"]["today"]}
        self.assertEqual(set(es.HOP_UP) - today, set())

    def test_hop_state(self):
        cases = (([{"value": [0, "1"]}], "up"),
                 ([{"value": [0, "0"]}], "down"),
                 ([], "unknown"))
        for result, want in cases:
            with mock.patch.object(es, "q", return_value=result):
                self.assertEqual(es.hop_state("x"), want)


if __name__ == "__main__":
    unittest.main()
