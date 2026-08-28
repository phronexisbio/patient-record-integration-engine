"""Phase 0 / Section 0b: run_manifest.py captures dependency versions,
Synthea seed, git commit hash, and timestamp for every pipeline run."""

import json
import os

from common.run_manifest import build_manifest, write_run_manifest
from common.config import RANDOM_SEED


def test_manifest_contains_required_reproducibility_fields():
    manifest = build_manifest()
    assert manifest["random_seed"] == RANDOM_SEED
    assert "generated_at" in manifest
    assert "synthea" in manifest and manifest["synthea"]["version"]
    assert "docker_images" in manifest
    assert manifest["dependency_versions"]["pytest"] != "unknown"


def test_write_run_manifest_produces_valid_json_file(tmp_path):
    destination = os.path.join(tmp_path, "run_manifest.json")
    written_path = write_run_manifest(path=destination)
    assert written_path == destination
    with open(destination, encoding="utf-8") as fh:
        loaded = json.load(fh)
    assert loaded["random_seed"] == RANDOM_SEED
