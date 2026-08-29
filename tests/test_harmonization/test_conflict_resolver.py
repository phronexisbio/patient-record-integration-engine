"""Phase 3d: conflict_resolver.py -- same fact, different sources,
different values -> an explicit rule, never a silent overwrite. Sources
that agree are logged too (never dropped silently)."""

import os

from common.config import CCDA_DOCS_DIR
from common.models import MedicationRecord, SourceRef
from harmonization.conflict_resolver import MedicationCandidate, resolve_medication_conflict
from harmonization.structural_mapper import map_medication
from harmonization.unit_mapper import normalize_datetime
from ingestion.ccda_parser import parse_ccda_file
from ingestion.fhir_client import FHIRSourceClient, seed_fixture_patients

import pytest
import requests

from common.config import FHIR_BASE_URL


def _server_reachable() -> bool:
    try:
        return requests.get(f"{FHIR_BASE_URL}/metadata", timeout=3).status_code == 200
    except requests.exceptions.RequestException:
        return False


def _candidate(source_type, source_file_ref, status, authored_on_iso=""):
    record = MedicationRecord(
        source=SourceRef(source_type=source_type, source_file_ref=source_file_ref),
        code="314076",
        code_system_raw="RxNorm",
        display="lisinopril",
        status_raw=status,
    )
    resource, _ = map_medication(record)
    return MedicationCandidate(resource=resource, source=record.source, authored_on_iso=authored_on_iso)


def test_single_source_is_not_a_conflict():
    candidates = [_candidate("fhir", "a", "active", "2026-01-01")]
    resolution, log = resolve_medication_conflict("314076", candidates)

    assert not resolution.had_conflict
    assert resolution.rule_applied == "single_source_no_conflict"
    assert resolution.winning_candidate.resource.status == "active"
    assert len(log) == 1


def test_consistent_across_sources_is_logged_as_a_conclusion_not_dropped():
    """Clean case: two sources agree -- still logged explicitly, not
    silently skipped just because there's nothing to resolve."""
    candidates = [
        _candidate("ccda", "a.xml", "active", "2025-01-01"),
        _candidate("fhir", "b", "active", "2025-06-01"),
    ]
    resolution, log = resolve_medication_conflict("314076", candidates)

    assert not resolution.had_conflict
    assert resolution.rule_applied == "consistent_across_sources"
    assert len(log) == 1
    assert log[0].confidence == 1.0


def test_real_conflicting_status_resolves_via_most_recent_source_wins():
    """Hard case, real data: docs/fixture_discrepancies.md profile 4 --
    CCDA marks lisinopril 'completed' (historical), the FHIR-native
    source has an 'active' MedicationRequest for the same drug dated
    later. Must resolve to the more recent value and log both sides of
    the conflict, not just overwrite silently."""
    candidates = [
        _candidate("ccda", "arnold338.xml", "completed", "2021-06-01"),
        _candidate("fhir", "arnold338-fhir", "active", "2026-06-30"),
    ]
    resolution, log = resolve_medication_conflict("314076", candidates)

    assert resolution.had_conflict
    assert resolution.rule_applied == "most_recent_source_wins"
    assert resolution.winning_candidate.resource.status == "active"

    # both the winner and the superseded value are logged
    assert any(e.harmonized_value == "active" for e in log)
    assert any("superseded_by" in e.harmonized_value for e in log)


def test_conflict_with_no_timestamp_is_flagged_for_manual_review_not_guessed():
    """Hard case: a genuine conflict where neither source has a
    timestamp to break the tie -- must be flagged, not arbitrarily
    resolved."""
    candidates = [
        _candidate("ccda", "a.xml", "completed"),
        _candidate("fhir", "b", "active"),
    ]
    resolution, log = resolve_medication_conflict("314076", candidates)

    assert resolution.had_conflict
    assert resolution.winning_candidate is None
    assert resolution.rule_applied == "flagged_for_manual_review:no_timestamp_to_break_tie"
    assert resolution.confidence == 0.0


def test_resolution_is_deterministic_regardless_of_candidate_input_order():
    a = _candidate("ccda", "a.xml", "completed", "2021-06-01")
    b = _candidate("fhir", "b", "active", "2026-06-30")

    result_1, _ = resolve_medication_conflict("314076", [a, b])
    result_2, _ = resolve_medication_conflict("314076", [b, a])

    assert result_1.winning_candidate.resource.status == result_2.winning_candidate.resource.status == "active"


@pytest.mark.skipif(not _server_reachable(), reason="HAPI FHIR server not reachable (run scripts/bootstrap.sh)")
def test_arnold338_end_to_end_against_real_ingested_fixture_data():
    """Same conflict as above, but pulling the CCDA and FHIR records
    through the real parsers rather than hand-built fixtures, end to
    end."""
    fhir_client = FHIRSourceClient()
    patient_ids = seed_fixture_patients(fhir_client)
    fhir_record = fhir_client.fetch_patient_record(patient_ids["arnold338_hartmann983"])
    ccda_record = parse_ccda_file(os.path.join(CCDA_DOCS_DIR, "arnold338_hartmann983.xml"))

    candidates = []
    for med in fhir_record.medications:
        if med.code == "314076":
            resource, _ = map_medication(med)
            iso, _, _ = normalize_datetime(med.authored_on_raw, "fhir")
            candidates.append(MedicationCandidate(resource=resource, source=med.source, authored_on_iso=iso))
    for med in ccda_record.medications:
        if med.code == "314076":
            resource, _ = map_medication(med)
            iso, _, _ = normalize_datetime(med.authored_on_raw, "ccda")
            candidates.append(MedicationCandidate(resource=resource, source=med.source, authored_on_iso=iso))

    assert {c.resource.status for c in candidates} == {"active", "completed"}

    resolution, log = resolve_medication_conflict("314076", candidates)
    assert resolution.had_conflict
    assert resolution.winning_candidate.resource.status == "active"
