"""Writes docs/run_manifest.json next to docs/harmonization_decisions.md
after each pipeline run, per docs/BUILD_PLAN.md Section 0b -- so any given
output can be traced back to exactly the code and data that produced it.
"""

from __future__ import annotations

import json
import subprocess
from datetime import datetime, timezone
from importlib.metadata import version as pkg_version, PackageNotFoundError

from common.config import (
    DOCS_DIR,
    RANDOM_SEED,
    SYNTHEA_COMMIT,
    SYNTHEA_VERSION,
    SYNTHEA_POPULATION_SIZE,
    SYNTHEA_STATE,
    HAPI_FHIR_IMAGE,
    POSTGRES_IMAGE,
)

TRACKED_PACKAGES = [
    "hl7apy",
    "lxml",
    "fhir.resources",
    "fhirclient",
    "recordlinkage",
    "sqlalchemy",
    "psycopg2-binary",
    "pytest",
]


def _git_commit_hash() -> str | None:
    try:
        result = subprocess.run(
            ["git", "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            check=True,
        )
        return result.stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def _dependency_versions() -> dict[str, str]:
    versions: dict[str, str] = {}
    for name in TRACKED_PACKAGES:
        try:
            versions[name] = pkg_version(name)
        except PackageNotFoundError:
            versions[name] = "unknown"
    return versions


def build_manifest() -> dict:
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "git_commit": _git_commit_hash(),
        "random_seed": RANDOM_SEED,
        "synthea": {
            "version": SYNTHEA_VERSION,
            "commit": SYNTHEA_COMMIT,
            "population_size": SYNTHEA_POPULATION_SIZE,
            "state": SYNTHEA_STATE,
        },
        "docker_images": {
            "hapi_fhir": HAPI_FHIR_IMAGE,
            "postgres": POSTGRES_IMAGE,
        },
        "dependency_versions": _dependency_versions(),
    }


def write_run_manifest(path: str | None = None) -> str:
    import os

    destination = path or os.path.join(DOCS_DIR, "run_manifest.json")
    manifest = build_manifest()
    with open(destination, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2, sort_keys=True)
        fh.write("\n")
    return destination


if __name__ == "__main__":
    written_to = write_run_manifest()
    print(f"Wrote {written_to}")
