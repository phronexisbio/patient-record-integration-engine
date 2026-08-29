"""Phase 5: medication_reconciliation.py -- the proof-of-value module.

Per docs/BUILD_PLAN.md Phase 5, this "should visibly depend on both
identity resolution and harmonization having succeeded" -- the
integration tests below are exactly that dependency made explicit:
they query the *assembled* HAPI FHIR store (only coherent because
Phase 2 linked the three sources' records to one canonical Patient and
Phase 3 normalized every drug code to RxNorm before Phase 4 wrote it)
and assert the reconciled view is only possible because of that work.
"""

import os

import pytest
import requests

from analysis.medication_reconciliation import (
    MedicationEvent,
    infer_source_type,
    reconcile_medications,
    render_medication_list_markdown,
)
from common.config import CCDA_DOCS_DIR, FHIR_BASE_URL, HL7V2_FEEDS_DIR

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _server_reachable() -> bool:
    try:
        return requests.get(f"{FHIR_BASE_URL}/metadata", timeout=3).status_code == 200
    except requests.exceptions.RequestException:
        return False


class TestInferSourceType:
    def test_ccda_source_file_ref(self):
        assert infer_source_type(os.path.join(CCDA_DOCS_DIR, "x.xml"), FHIR_BASE_URL) == "ccda"

    def test_hl7v2_source_file_ref(self):
        assert infer_source_type(os.path.join(HL7V2_FEEDS_DIR, "x.hl7"), FHIR_BASE_URL) == "hl7v2"

    def test_fhir_source_file_ref(self):
        assert infer_source_type(f"{FHIR_BASE_URL}#MedicationRequest/1", FHIR_BASE_URL) == "fhir"

    def test_unrecognized_source_file_ref(self):
        assert infer_source_type("something-else", FHIR_BASE_URL) == "unknown"


class TestRenderMedicationListMarkdown:
    def _event(self, code, display, status, date, source_type, is_current):
        return MedicationEvent(
            code=code, display=display, status=status, event_date=date,
            source_type=source_type, source_file_ref="x", is_current=is_current,
        )

    def test_empty_list_renders_a_clear_message(self):
        markdown = render_medication_list_markdown("Jane Doe", [])
        assert "No medications found" in markdown

    def test_groups_by_drug_and_marks_the_current_row(self):
        events = [
            self._event("314076", "lisinopril", "completed", "2021-06-01", "ccda", False),
            self._event("314076", "lisinopril", "active", "2026-06-30", "fhir", True),
        ]
        markdown = render_medication_list_markdown("Jane Doe", events)

        assert "lisinopril" in markdown
        assert "Current status: **active**" in markdown
        assert markdown.count("| 2021-06-01 |") == 1
        assert markdown.count("| 2026-06-30 |") == 1


pytestmark_integration = pytest.mark.skipif(
    not _server_reachable(), reason="HAPI FHIR server not reachable (run scripts/bootstrap.sh and src/pipeline.py)"
)


@pytestmark_integration
class TestReconcileMedicationsRealArnold338:
    """Integration tests against the real assembled pipeline output for
    arnold338 -- the patient Phase 0 deliberately built a cross-source
    medication conflict for."""

    @classmethod
    @pytest.fixture(scope="class")
    def arnold338_patient_id(cls):
        response = requests.get(
            f"{FHIR_BASE_URL}/Patient",
            params={
                "identifier": "urn:patient-record-integration-engine:resolved-patient-mrn|adad1a91-8f04-66f2-733a-85e71ca30aac"
            },
        )
        entries = response.json().get("entry", [])
        if not entries:
            pytest.skip("Pipeline has not been run yet (run src/pipeline.py or scripts/bootstrap.sh)")
        return entries[0]["resource"]["id"]

    def test_reconciled_list_spans_all_three_sources(self, arnold338_patient_id):
        """Only possible because identity resolution (Phase 2) linked
        all three of arnold338's source records to this one canonical
        Patient -- if it hadn't, this query would only see whichever
        source's data happened to be attached to this particular id."""
        events = reconcile_medications(FHIR_BASE_URL, arnold338_patient_id)
        source_types = {e.source_type for e in events}
        assert source_types == {"ccda", "fhir", "hl7v2"}

    def test_reconciled_list_groups_by_normalized_rxnorm_code_not_raw_source_code(self, arnold338_patient_id):
        """Only possible because terminology harmonization (Phase 3)
        normalized every source's drug code to the same RxNorm code
        (314076) before assembly wrote it -- grouping by `code` here
        would otherwise split the same real drug into separate,
        unrelated rows per source."""
        events = reconcile_medications(FHIR_BASE_URL, arnold338_patient_id)
        lisinopril_events = [e for e in events if e.code == "314076"]
        assert len(lisinopril_events) >= 3  # at least one per source
        assert {e.source_type for e in lisinopril_events} == {"ccda", "fhir", "hl7v2"}

    def test_reconciled_list_is_chronologically_ordered(self, arnold338_patient_id):
        events = reconcile_medications(FHIR_BASE_URL, arnold338_patient_id)
        lisinopril_dates = [e.event_date for e in events if e.code == "314076"]
        assert lisinopril_dates == sorted(lisinopril_dates)

    def test_exactly_one_current_event_per_drug(self, arnold338_patient_id):
        """Deduplicated: the reconciled view names exactly one current
        status per drug, not one per source."""
        events = reconcile_medications(FHIR_BASE_URL, arnold338_patient_id)
        current_lisinopril_events = [e for e in events if e.code == "314076" and e.is_current]
        assert len(current_lisinopril_events) == 1

    def test_current_status_is_the_most_recent_event_the_hl7v2_pharmacy_fill(self, arnold338_patient_id):
        """The specific, deliberately-designed outcome for this patient:
        an HL7v2 pharmacy-fill event postdates even FHIR's active order,
        so it -- not FHIR's 'active' -- is the current evidence."""
        events = reconcile_medications(FHIR_BASE_URL, arnold338_patient_id)
        current = next(e for e in events if e.code == "314076" and e.is_current)
        assert current.source_type == "hl7v2"

    def test_no_literal_duplicate_events(self, arnold338_patient_id):
        events = reconcile_medications(FHIR_BASE_URL, arnold338_patient_id)
        keys = [(e.code, e.event_date, e.source_type) for e in events]
        assert len(keys) == len(set(keys))
