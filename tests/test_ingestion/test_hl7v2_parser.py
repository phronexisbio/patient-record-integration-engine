"""Phase 1: hl7v2_parser.py extracts fields faithfully, without
normalizing them (that's harmonization's job)."""

import os

import pytest

from common.config import HL7V2_FEEDS_DIR
from ingestion.hl7v2_parser import (
    parse_adt_a01,
    parse_hl7v2_file,
    parse_oru_r01,
    parse_rds_o13,
    read_hl7v2_file,
)

ADT_FIXTURE = os.path.join(HL7V2_FEEDS_DIR, "alvaro283_hudson301_adt_a01.hl7")
ORU_FIXTURE = os.path.join(HL7V2_FEEDS_DIR, "alvaro283_hudson301_oru_r01.hl7")
RDS_FIXTURE = os.path.join(HL7V2_FEEDS_DIR, "arnold338_hartmann983_rds_o13.hl7")
MISSING_HL7V2_SSN_FIXTURE = os.path.join(HL7V2_FEEDS_DIR, "alyssa971_schuppe920_adt_a01.hl7")

pytestmark = pytest.mark.skipif(not os.path.isfile(ADT_FIXTURE), reason="HL7v2 fixtures not generated")


def test_read_hl7v2_file_preserves_cr_segment_terminator():
    content = read_hl7v2_file(ADT_FIXTURE)
    assert "\r" in content
    assert "\n" not in content


def test_parse_adt_a01_extracts_identity_and_encounter():
    content = read_hl7v2_file(ADT_FIXTURE)
    record = parse_adt_a01(content, source_file_ref=ADT_FIXTURE)

    assert record.identity.family_name == "Hudson301"
    assert record.identity.given_names == ["Alvaro283", "Nathan164"]
    assert record.identity.gender_raw == "M"
    assert record.identity.birth_date_raw == "19740204"
    assert record.identity.ssn == "999-65-9793"
    assert record.identity.source.source_type == "hl7v2"
    assert record.identity.source.source_file_ref == ADT_FIXTURE

    assert len(record.encounters) == 1
    assert record.encounters[0].class_or_type_raw == "I"

    assert record.conditions == []
    assert record.medications == []
    assert record.observations == []


def test_parse_adt_a01_missing_ssn_source_yields_none():
    content = read_hl7v2_file(MISSING_HL7V2_SSN_FIXTURE)
    record = parse_adt_a01(content, source_file_ref=MISSING_HL7V2_SSN_FIXTURE)
    assert record.identity.ssn is None


def test_parse_oru_r01_extracts_observation():
    content = read_hl7v2_file(ORU_FIXTURE)
    record = parse_oru_r01(content, source_file_ref=ORU_FIXTURE)

    assert len(record.observations) == 1
    obs = record.observations[0]
    assert obs.code == "4548-4"
    assert obs.code_system_raw == "LN"  # raw as encoded -- not yet normalized to "http://loinc.org"
    assert obs.value_raw
    assert obs.status_raw == "F"


def test_parse_rds_o13_extracts_pharmacy_fill_as_medication():
    content = read_hl7v2_file(RDS_FIXTURE)
    record = parse_rds_o13(content, source_file_ref=RDS_FIXTURE)

    assert len(record.medications) == 1
    med = record.medications[0]
    assert med.code == "314076"
    assert med.code_system_raw == "RXNORM"
    assert med.dispense_date_raw
    assert med.dispensed_quantity_raw == "30"


def test_parse_hl7v2_file_dispatches_by_message_type():
    adt = parse_hl7v2_file(ADT_FIXTURE)
    assert adt.encounters and not adt.observations and not adt.medications

    oru = parse_hl7v2_file(ORU_FIXTURE)
    assert oru.observations and not oru.encounters and not oru.medications

    rds = parse_hl7v2_file(RDS_FIXTURE)
    assert rds.medications and not rds.encounters and not rds.observations


def test_every_committed_hl7v2_fixture_parses_without_error():
    for filename in os.listdir(HL7V2_FEEDS_DIR):
        if filename.endswith(".hl7"):
            record = parse_hl7v2_file(os.path.join(HL7V2_FEEDS_DIR, filename))
            assert record.identity.family_name
