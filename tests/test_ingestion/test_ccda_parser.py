"""Phase 1: ccda_parser.py extracts fields faithfully, without
normalizing them (that's harmonization's job)."""

import os

import pytest

from common.config import CCDA_DOCS_DIR
from ingestion.ccda_parser import parse_ccda_file

ARNOLD_FIXTURE = os.path.join(CCDA_DOCS_DIR, "arnold338_hartmann983.xml")
MISSING_SSN_FIXTURE = os.path.join(CCDA_DOCS_DIR, "alvaro283_hudson301.xml")

pytestmark = pytest.mark.skipif(not os.path.isfile(ARNOLD_FIXTURE), reason="CCDA fixtures not generated")


def test_parse_ccda_extracts_identity():
    record = parse_ccda_file(ARNOLD_FIXTURE)
    identity = record.identity

    assert identity.family_name == "Hartmann983"
    assert identity.given_names == ["Arnold338"]
    assert identity.gender_raw == "M"
    assert identity.birth_date_raw == "19710420"
    assert identity.ssn == "999-17-4768"
    assert identity.city == "Wilbraham"
    assert identity.source.source_type == "ccda"


def test_parse_ccda_missing_ssn_source_yields_none():
    record = parse_ccda_file(MISSING_SSN_FIXTURE)
    assert record.identity.ssn is None


def test_parse_ccda_extracts_problem_list():
    record = parse_ccda_file(ARNOLD_FIXTURE)
    assert len(record.conditions) == 1
    condition = record.conditions[0]
    assert condition.code == "105531004"
    assert condition.code_system_raw == "SNOMED CT"  # raw as encoded, not yet a normalized system URI
    assert condition.onset_date_raw == "19890613"


def test_parse_ccda_extracts_medication_list_with_status():
    record = parse_ccda_file(ARNOLD_FIXTURE)
    assert len(record.medications) == 1
    medication = record.medications[0]
    assert medication.code == "314076"
    assert medication.code_system_raw == "RxNorm"
    assert medication.status_raw == "completed"  # deliberate conflict vs. the FHIR source's "active"


def test_parse_ccda_extracts_encounters():
    record = parse_ccda_file(ARNOLD_FIXTURE)
    assert len(record.encounters) == 1
    assert record.encounters[0].encounter_id


def test_every_committed_ccda_fixture_parses_without_error():
    for filename in os.listdir(CCDA_DOCS_DIR):
        if filename.endswith(".xml"):
            record = parse_ccda_file(os.path.join(CCDA_DOCS_DIR, filename))
            assert record.identity.family_name
            assert len(record.conditions) >= 1
            assert len(record.medications) >= 1
