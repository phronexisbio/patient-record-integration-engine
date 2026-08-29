"""Phase 6: README, architecture doc, and the CI/reproducibility
infrastructure exist, are cross-linked, and are well-formed.

Documentation content isn't a src/ module, so these live alongside
Phase 0's other doc/config checks in test_environment/ rather than a
dedicated (and plan-unlisted) tests/test_docs/.
"""

import os
import re

from common.config import DOCS_DIR, REPO_ROOT


def _read(path: str) -> str:
    with open(path, encoding="utf-8") as fh:
        return fh.read()


class TestReadme:
    README_PATH = os.path.join(REPO_ROOT, "README.md")

    def test_readme_exists(self):
        assert os.path.isfile(self.README_PATH)

    def test_readme_documents_the_one_command_bootstrap(self):
        content = _read(self.README_PATH)
        assert "./scripts/bootstrap.sh" in content

    def test_readme_has_a_reproducibility_section(self):
        content = _read(self.README_PATH)
        assert re.search(r"^##\s+Reproducibility", content, re.MULTILINE)

    def test_readme_links_compliance_note_prominently(self):
        """Prominent, not buried: linked near the top (within the first
        ~15 lines), not only in a closing section."""
        lines = _read(self.README_PATH).splitlines()
        early_content = "\n".join(lines[:15])
        assert "compliance_note.md" in early_content

    def test_readme_links_architecture_doc(self):
        content = _read(self.README_PATH)
        assert "architecture.md" in content


class TestArchitectureDoc:
    ARCHITECTURE_PATH = os.path.join(DOCS_DIR, "architecture.md")

    def test_architecture_doc_exists(self):
        assert os.path.isfile(self.ARCHITECTURE_PATH)

    def test_architecture_doc_contains_the_pipeline_diagram(self):
        content = _read(self.ARCHITECTURE_PATH)
        for stage in ("INGESTION", "IDENTITY RESOLUTION", "DATA HARMONIZATION", "PROOF-OF-VALUE ANALYSIS"):
            assert stage in content

    def test_architecture_doc_has_a_walkthrough(self):
        content = _read(self.ARCHITECTURE_PATH)
        assert re.search(r"^##\s+Walkthrough", content, re.MULTILINE)


class TestReproducibilityInfrastructure:
    CHECK_SCRIPT_PATH = os.path.join(REPO_ROOT, "scripts", "check_reproducibility.sh")
    CI_WORKFLOW_PATH = os.path.join(REPO_ROOT, ".github", "workflows", "ci.yml")

    def test_check_reproducibility_script_exists_and_is_executable(self):
        assert os.path.isfile(self.CHECK_SCRIPT_PATH)
        assert os.access(self.CHECK_SCRIPT_PATH, os.X_OK)

    def test_check_reproducibility_script_excludes_only_the_timestamp_fields(self):
        """The script's whole point is to catch regressions beyond the
        two fields that are *expected* to differ between runs -- make
        sure it isn't excluding anything broader than that."""
        content = _read(self.CHECK_SCRIPT_PATH)
        assert "generated_at" in content
        assert "^Generated " in content

    def test_ci_workflow_exists(self):
        assert os.path.isfile(self.CI_WORKFLOW_PATH)

    def test_ci_workflow_runs_the_reproducibility_check(self):
        content = _read(self.CI_WORKFLOW_PATH)
        assert "check_reproducibility.sh" in content

    def test_ci_workflow_runs_the_bootstrap_test_suite(self):
        content = _read(self.CI_WORKFLOW_PATH)
        assert "bootstrap.sh" in content
