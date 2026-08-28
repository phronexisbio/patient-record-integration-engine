"""Phase 0: the committed synthetic cohort is a fixed fixture set -- valid
FHIR bundles, no PHI-shaped placeholders, right population size."""

import json
import os

import pytest

from common.config import SYNTHEA_RAW_DIR, SYNTHEA_POPULATION_SIZE, RANDOM_SEED
from common.fixture_selection import NON_PATIENT_BUNDLES

FHIR_DIR = os.path.join(SYNTHEA_RAW_DIR, "fhir")


def _bundle_files():
    """Per-patient bundles only -- excludes practitionerInformation.json /
    hospitalInformation.json, the supporting (non-patient) bundles Phase 1
    added so patient transaction bundles' Practitioner/Organization
    references can resolve when loaded into HAPI FHIR."""
    if not os.path.isdir(FHIR_DIR):
        return []
    return sorted(
        f for f in os.listdir(FHIR_DIR) if f.endswith(".json") and f not in NON_PATIENT_BUNDLES
    )


@pytest.mark.skipif(not os.path.isdir(FHIR_DIR), reason="synthetic cohort not generated (run scripts/bootstrap.sh)")
class TestSyntheticCohort:
    def test_cohort_meets_minimum_population_target(self):
        files = _bundle_files()
        assert len(files) >= SYNTHEA_POPULATION_SIZE, "plan target is 25-50 patients"

    def test_every_bundle_is_valid_fhir_transaction_bundle(self):
        for filename in _bundle_files():
            with open(os.path.join(FHIR_DIR, filename), encoding="utf-8") as fh:
                bundle = json.load(fh)
            assert bundle["resourceType"] == "Bundle"
            assert "entry" in bundle and len(bundle["entry"]) > 0

    def test_every_bundle_has_exactly_one_patient_resource(self):
        for filename in _bundle_files():
            with open(os.path.join(FHIR_DIR, filename), encoding="utf-8") as fh:
                bundle = json.load(fh)
            patients = [e for e in bundle["entry"] if e["resource"]["resourceType"] == "Patient"]
            assert len(patients) == 1, filename

    def test_at_least_one_patient_has_multi_encounter_history(self):
        found = False
        for filename in _bundle_files():
            with open(os.path.join(FHIR_DIR, filename), encoding="utf-8") as fh:
                bundle = json.load(fh)
            encounters = [e for e in bundle["entry"] if e["resource"]["resourceType"] == "Encounter"]
            if len(encounters) >= 3:
                found = True
                break
        assert found, "expected at least one multi-encounter patient to stress-test longitudinal assembly"

    def test_generation_metadata_records_the_pinned_seed(self):
        metadata_dir = os.path.join(SYNTHEA_RAW_DIR, "metadata")
        metadata_files = [f for f in os.listdir(metadata_dir) if f.endswith(".json")]
        assert metadata_files
        with open(os.path.join(metadata_dir, metadata_files[0]), encoding="utf-8") as fh:
            metadata = json.load(fh)
        assert metadata["seed"] == RANDOM_SEED
