"""Phase 3 Definition of Done: docs/harmonization_decisions.md is
generated (not hand-written) by scripts/generate_harmonization_decisions.py
and is readable by a non-engineer reviewer.

Requires the Docker stack (HAPI FHIR) to be up, since generating the
document runs the real ingestion + harmonization pipeline -- skipped
otherwise, consistent with other Docker-dependent tests in this suite.
"""

import os

import pytest
import requests

from common.config import DOCS_DIR, FHIR_BASE_URL

DOC_PATH = os.path.join(DOCS_DIR, "harmonization_decisions.md")


def _server_reachable() -> bool:
    try:
        return requests.get(f"{FHIR_BASE_URL}/metadata", timeout=3).status_code == 200
    except requests.exceptions.RequestException:
        return False


pytestmark = pytest.mark.skipif(not _server_reachable(), reason="HAPI FHIR server not reachable (run scripts/bootstrap.sh)")


@pytest.fixture(scope="module")
def generated_document():
    import subprocess
    import sys

    repo_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    result = subprocess.run(
        [sys.executable, os.path.join(repo_root, "scripts", "generate_harmonization_decisions.py")],
        capture_output=True,
        text=True,
        cwd=repo_root,
    )
    assert result.returncode == 0, result.stderr
    with open(DOC_PATH, encoding="utf-8") as fh:
        return fh.read()


def test_document_has_a_summary_a_reviewer_can_scan_before_the_full_table(generated_document):
    assert "## Summary" in generated_document
    summary_section = generated_document.split("## Summary")[1].split("##")[0]
    assert "| Stage | Rule applied | Count |" in summary_section


def test_document_covers_all_four_harmonization_stages(generated_document):
    for title in (
        "Structural Harmonization",
        "Terminology Harmonization",
        "Unit & Value Harmonization",
        "Conflict & Duplicate Resolution",
    ):
        assert f"## {title}" in generated_document


def test_document_contains_the_arnold338_medication_conflict_resolution(generated_document):
    assert "most_recent_source_wins" in generated_document
    assert "arnold338" in generated_document.lower()


def test_document_has_zero_unexplained_flagged_entries(generated_document):
    """Every value this project has a real mapping strategy for should
    resolve with confidence -- a non-zero flagged count here would mean
    either a genuinely unmapped source value (fine, and it'll be listed)
    or a mapping gap that should have a lookup entry."""
    assert "**Flagged for manual review (confidence 0.0): 0**" in generated_document
