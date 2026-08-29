"""Phase 4 (plan-required): end-to-end assembly against the real HAPI
FHIR server -- querying a resolved patient returns resources from all
three original sources, each traceable back to its origin, and running
assembly twice does not create duplicates.

Requires the Docker stack (HAPI FHIR + Postgres) to be up -- skipped
otherwise. Runs the real pipeline (slow: dozens of HTTP round-trips) so
this module's tests are deliberately few and high-value rather than
exhaustive.
"""

import os

import pytest
import requests

from common.config import FHIR_BASE_URL
from identity_resolution.match_registry import get_engine

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def _server_reachable() -> bool:
    try:
        return requests.get(f"{FHIR_BASE_URL}/metadata", timeout=3).status_code == 200
    except requests.exceptions.RequestException:
        return False


def _postgres_reachable() -> bool:
    try:
        from sqlalchemy import text

        with get_engine().connect() as conn:
            conn.execute(text("SELECT 1"))
        return True
    except Exception:
        return False


pytestmark = pytest.mark.skipif(
    not (_server_reachable() and _postgres_reachable()),
    reason="Docker stack not reachable (run scripts/bootstrap.sh)",
)


def _run_pipeline() -> None:
    import subprocess
    import sys

    result = subprocess.run(
        [sys.executable, "-m", "src.pipeline"],
        capture_output=True,
        text=True,
        cwd=REPO_ROOT,
        env={**os.environ, "PYTHONPATH": os.path.join(REPO_ROOT, "src")},
    )
    assert result.returncode == 0, result.stderr


def _resource_counts() -> dict[str, int]:
    counts = {}
    for resource_type in ("Patient", "Condition", "MedicationRequest", "Observation", "Encounter", "Provenance"):
        response = requests.get(f"{FHIR_BASE_URL}/{resource_type}", params={"_total": "accurate", "_summary": "count"})
        counts[resource_type] = response.json()["total"]
    return counts


@pytest.fixture(scope="module")
def pipeline_run_twice():
    _run_pipeline()
    counts_after_first_run = _resource_counts()
    _run_pipeline()
    counts_after_second_run = _resource_counts()
    return counts_after_first_run, counts_after_second_run


def test_rerunning_the_pipeline_does_not_duplicate_clinical_resources(pipeline_run_twice):
    first, second = pipeline_run_twice
    for resource_type in ("Patient", "Condition", "MedicationRequest", "Observation", "Encounter"):
        assert first[resource_type] == second[resource_type], (
            f"{resource_type} count changed on re-run: {first[resource_type]} -> {second[resource_type]} "
            "(expected upsert, got duplication)"
        )


def test_rerunning_the_pipeline_still_records_fresh_provenance(pipeline_run_twice):
    """Provenance is deliberately not upserted -- each run is its own
    record that the fact was confirmed again -- so unlike the clinical
    resources above, its count is expected to grow."""
    first, second = pipeline_run_twice
    assert second["Provenance"] > first["Provenance"]


def test_resolved_patient_has_resources_traceable_to_all_three_sources(pipeline_run_twice):
    """The plan-required check: querying the FHIR server for a resolved
    patient returns resources from all three original sources, each
    traceable back to its origin via a Provenance record."""
    patient_search = requests.get(
        f"{FHIR_BASE_URL}/Patient",
        params={"identifier": "urn:patient-record-integration-engine:resolved-patient-mrn|adad1a91-8f04-66f2-733a-85e71ca30aac"},
    )
    entries = patient_search.json().get("entry", [])
    assert len(entries) == 1
    patient_id = entries[0]["resource"]["id"]

    # Encounters, unlike Condition (CCDA+FHIR only) or MedicationRequest
    # (all three, but only for arnold338 specifically, via its RDS^O13
    # pharmacy fill), come from all three sources for every fixture
    # patient -- HL7v2's ADT^A01, CCDA's Encounters section, and FHIR's
    # native Encounter history -- making this the resource type to check
    # for the plan's "all three sources" requirement in general.
    encounter_search = requests.get(f"{FHIR_BASE_URL}/Encounter", params={"patient": patient_id, "_count": "200"})
    encounters = [e["resource"] for e in encounter_search.json().get("entry", [])]
    source_refs = {
        identifier["value"]
        for encounter in encounters
        for identifier in encounter.get("identifier", [])
        if identifier["system"] == "urn:patient-record-integration-engine:source-file-ref"
    }
    source_types_present = set()
    if any("ccda_docs" in ref for ref in source_refs):
        source_types_present.add("ccda")
    if any("hl7v2_feeds" in ref for ref in source_refs):
        source_types_present.add("hl7v2")
    if any(FHIR_BASE_URL in ref for ref in source_refs):
        source_types_present.add("fhir")

    assert source_types_present == {"ccda", "hl7v2", "fhir"}, (
        f"expected Encounters traceable back to all three sources, got: {source_types_present}"
    )

    # Every resource with a source_file_ref identifier must have a
    # corresponding Provenance record pointing at it -- traceability
    # isn't just the inline tag, it's a queryable resource of its own.
    for encounter in encounters[:5]:  # a sample is enough; checking all would be slow and redundant
        provenance_search = requests.get(
            f"{FHIR_BASE_URL}/Provenance",
            params={"target": f"Encounter/{encounter['id']}"},
        )
        provenance_entries = provenance_search.json().get("entry", [])
        assert provenance_entries, f"Encounter/{encounter['id']} has no Provenance record pointing at it"
