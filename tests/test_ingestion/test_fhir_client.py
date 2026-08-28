"""Phase 1: fhir_client.py pulls Patient/Encounter/Observation/Condition/
MedicationRequest from a live FHIR R4 server via real REST calls, and
extracts fields faithfully without normalizing them.

Requires the HAPI FHIR server from docker-compose.yml to be up (see
scripts/bootstrap.sh) -- skipped otherwise, consistent with the
Phase 0 pattern for tests that need the Docker stack.
"""

import os

import pytest
import requests

from common.config import FHIR_BASE_URL
from ingestion.fhir_client import FHIRSourceClient, seed_fixture_patients


def _server_reachable() -> bool:
    try:
        response = requests.get(f"{FHIR_BASE_URL}/metadata", timeout=3)
        return response.status_code == 200
    except requests.exceptions.RequestException:
        return False


pytestmark = pytest.mark.skipif(not _server_reachable(), reason="HAPI FHIR server not reachable (run scripts/bootstrap.sh)")


@pytest.fixture(scope="module")
def seeded_patient_ids():
    client = FHIRSourceClient()
    return client, seed_fixture_patients(client)


def test_seed_fixture_patients_returns_the_five_fixture_patients(seeded_patient_ids):
    _, patient_ids = seeded_patient_ids
    assert set(patient_ids) == {
        "alvaro283_hudson301",
        "alyssa971_schuppe920",
        "amalia471_chavarría957",
        "amber507_homenick806",
        "arnold338_hartmann983",
    }
    for fhir_id in patient_ids.values():
        assert fhir_id.isdigit() or fhir_id  # HAPI-assigned server id


def test_fetch_patient_record_extracts_identity(seeded_patient_ids):
    client, patient_ids = seeded_patient_ids
    record = client.fetch_patient_record(patient_ids["arnold338_hartmann983"])

    assert record.identity.family_name == "Hartmann983"
    assert "Arnold338" in record.identity.given_names
    assert record.identity.gender_raw == "male"  # raw as FHIR encodes it, not yet normalized to HL7v2's "M"
    assert record.identity.ssn == "999-17-4768"
    assert record.identity.source.source_type == "fhir"


def test_fetch_patient_record_extracts_all_five_resource_categories(seeded_patient_ids):
    client, patient_ids = seeded_patient_ids
    record = client.fetch_patient_record(patient_ids["arnold338_hartmann983"])

    assert len(record.conditions) > 0
    assert len(record.medications) > 0
    assert len(record.observations) > 0
    assert len(record.encounters) > 0


def test_fetch_patient_record_finds_the_active_medication_conflicting_with_ccda(seeded_patient_ids):
    """Arnold338's discrepancy profile: CCDA marks lisinopril 'completed'
    while the FHIR source has an 'active' MedicationRequest for the same
    drug -- this is the conflict Phase 3d/5 are meant to resolve."""
    client, patient_ids = seeded_patient_ids
    record = client.fetch_patient_record(patient_ids["arnold338_hartmann983"])

    lisinopril_statuses = {m.status_raw for m in record.medications if m.code == "314076"}
    assert "active" in lisinopril_statuses


def test_find_patient_fhir_id_returns_none_for_unknown_identifier(seeded_patient_ids):
    client, _ = seeded_patient_ids
    assert client.find_patient_fhir_id("not-a-real-synthea-uuid") is None
