from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

MODULE_PATH = Path(__file__).resolve().parents[1] / "tools" / "asset_workspace.py"
SPEC = importlib.util.spec_from_file_location("asset_workspace", MODULE_PATH)
aw = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(aw)


class AssetWorkspaceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.imports = self.root / "imports"
        self.workspace = self.root / "workspace"
        self.active = self.workspace / "active"
        self.backups = self.workspace / "backups"
        self.patches = [
            patch.object(aw, "ROOT", self.root),
            patch.object(aw, "WORKSPACE", self.workspace),
            patch.object(aw, "IMPORTS", self.imports),
            patch.object(aw, "ACTIVE", self.active),
            patch.object(aw, "BACKUPS", self.backups),
        ]
        for item in self.patches:
            item.start()

    def tearDown(self):
        for item in reversed(self.patches):
            item.stop()
        self.temp.cleanup()

    def test_import_preview_and_hash_manifest(self):
        source = self.root / "source.zip"
        with zipfile.ZipFile(source, "w") as archive:
            archive.writestr("Art/atlas.png", b"original-art")
            archive.writestr("Audio/tide.wav", b"original-audio")
        result = aw.import_package(source, "atlas-test")
        manifest = json.loads((result / "assets" / "ASSET-MANIFEST.json").read_text())
        self.assertEqual(manifest["file_count"], 2)
        self.assertEqual(set(manifest["top_level_groups"]), {"Art", "Audio"})
        self.assertEqual(len(manifest["files"][0]["sha256"]), 64)

    def test_zip_path_traversal_is_rejected(self):
        source = self.root / "unsafe.zip"
        with zipfile.ZipFile(source, "w") as archive:
            archive.writestr("../escape.png", b"bad")
        with self.assertRaises(ValueError):
            aw.import_package(source, "unsafe")
        self.assertFalse((self.root / "escape.png").exists())

    def test_game_bundle_extension_is_rejected(self):
        source = self.root / "bundle.zip"
        with zipfile.ZipFile(source, "w") as archive:
            archive.writestr("payload.unity3d", b"not-allowed")
        with self.assertRaises(ValueError):
            aw.import_package(source, "bundle")

    def test_activate_backs_up_and_restore_recovers_previous(self):
        first = self.root / "first"
        first.mkdir()
        (first / "atlas.png").write_bytes(b"version-one")
        second = self.root / "second"
        second.mkdir()
        (second / "atlas.png").write_bytes(b"version-two")
        aw.import_package(first, "v1")
        aw.import_package(second, "v2")
        aw.activate("v1")
        self.assertEqual((self.active / "atlas.png").read_bytes(), b"version-one")
        aw.activate("v2")
        self.assertEqual((self.active / "atlas.png").read_bytes(), b"version-two")
        aw.restore(None)
        self.assertEqual((self.active / "atlas.png").read_bytes(), b"version-one")


if __name__ == "__main__":
    unittest.main()
