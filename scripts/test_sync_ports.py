"""Check profile updates against a small catalog without contacting GitHub."""

import tempfile
import unittest
from pathlib import Path

from sync_ports import END, START, discover, sync_profile


class ProfileSyncTest(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.profile = Path(directory.name) / "README.md"
        self.original = f"intro\n{START}\nold table\n{END}\nfooter\n"
        self.profile.write_text(self.original)
        self.rex = dict(name="Rex", repo="flynt-rex", category="Terminal", description="Theme import")
        self.repos = {"flynt-rex", "flynt-kitty"}

    def test_only_table_changes_and_second_run_is_clean(self):
        ports = [self.rex, dict(self.rex, name="Kitty", repo="flynt-kitty")]
        sync_profile(self.profile, ports, self.repos)
        expected = self.original.replace("old table", (
            "\n| Category | Ports |\n| :--- | :--- |\n"
            "| **Terminals** | [Rex](https://github.com/flynt-theme/flynt-rex) · "
            "[Kitty](https://github.com/flynt-theme/flynt-kitty) |\n"
        ))
        self.assertEqual(self.profile.read_text(), expected)
        sync_profile(self.profile, ports, self.repos)
        self.assertEqual(self.profile.read_text(), expected)

    def test_invalid_catalog_preserves_profile(self):
        for ports in [
            [],
            [self.rex, dict(self.rex, name="Another Rex")],
            [self.rex, dict(self.rex, name="REX", repo="flynt-kitty")],
            [dict(self.rex, repo="missing")],
            [dict(self.rex, category="Unknown")],
            [dict(self.rex, name="Rex | extra column")],
        ]:
            with self.subTest(ports=ports), self.assertRaises(ValueError):
                sync_profile(self.profile, ports, self.repos)
            self.assertEqual(self.profile.read_text(), self.original)

    def test_invalid_markers_preserve_profile(self):
        for text in ["no markers", END + START, START + START + END]:
            self.profile.write_text(text)
            with self.assertRaises(ValueError):
                sync_profile(self.profile, [self.rex], self.repos)
            self.assertEqual(self.profile.read_text(), text)

    def test_discovery_uses_live_membership_and_preserves_curated_labels(self):
        default = dict(topics=[], archived=False, fork=False, description=None)
        repos = [dict(default, name=name) for name in (
            "flynt", "strike", "flynt-theme.github.io", "flynt.nvim", "flynt-new-app", "flynt-rex",
        )]
        repos.extend([
            dict(default, name="flynt-retired", archived=True),
            dict(default, name="flynt-fork", fork=True),
            dict(default, name="flynt-tool", topics=["flynt-ignore"]),
            dict(default, name="flynt-term", topics=["terminal-theme"]),
            dict(default, name="flynt-app", topics=["flynt-cli", "terminal-theme"]),
        ])
        details = {
            "flynt.nvim": {"name": "Neovim", "category": "Editor"},
            "flynt-rex": {"name": "Rex", "category": "Terminal"},
            "flynt-gone": {"name": "Gone"},
        }
        ports = discover(repos, details)
        self.assertEqual(ports, discover(reversed(repos), details))
        self.assertEqual([(p["name"], p["category"]) for p in ports], [
            ("Neovim", "Editor"), ("Rex", "Terminal"), ("Term", "Terminal"),
            ("App", "CLI"), ("New App", "Other"),
        ])
