"""Phase 0: docs/compliance_note.md exists and is prominent/accurate."""

import os

from common.config import DOCS_DIR


def test_compliance_note_exists_and_states_synthetic_only():
    path = os.path.join(DOCS_DIR, "compliance_note.md")
    assert os.path.isfile(path)
    with open(path, encoding="utf-8") as fh:
        content = fh.read().lower()
    assert "synthetic" in content
    assert "synthea" in content
    assert "no real patient data" in content or "no real" in content
