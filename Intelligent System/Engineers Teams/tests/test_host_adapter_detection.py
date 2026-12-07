import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))

from host_adapter import detect_provider, load_adapter


class HostAdapterDetectionTests(unittest.TestCase):
    @patch("host_adapter.shutil.which", side_effect=lambda command: f"/fake/{command}")
    @patch.dict(os.environ, {}, clear=True)
    def test_cli_presence_never_guesses_active_provider(self, _which):
        result = detect_provider()
        self.assertEqual(result["provider"], "unknown")
        self.assertTrue(result["detected_cli"])
        self.assertEqual(result["provider_source"], "not_identified")

    @patch("host_adapter.shutil.which", return_value="/fake/claude")
    @patch.dict(os.environ, {"ENGINEER_AGENT_PROVIDER": "claude-code"}, clear=True)
    def test_explicit_host_identity_wins_over_cli_inventory(self, _which):
        result = detect_provider()
        self.assertEqual(result["provider"], "claude-code")
        self.assertEqual(result["provider_source"], "environment")

    @patch("host_adapter.shutil.which", return_value=None)
    @patch.dict(os.environ, {}, clear=True)
    def test_missing_active_host_is_blocked_not_guessed(self, _which):
        result = load_adapter()
        self.assertEqual(result.status, "BLOCKED")
        self.assertEqual(result.provider, "unknown")
        self.assertIsNone(result.adapter)


if __name__ == "__main__":
    unittest.main()
