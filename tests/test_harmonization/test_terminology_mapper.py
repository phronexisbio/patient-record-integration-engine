"""Phase 3b: terminology_mapper.py -- normalizes code-system identifiers
into canonical vocabulary URIs; unmapped local systems are flagged, not
guessed."""

from common.models import ConditionRecord, MedicationRecord, ObservationRecord, SourceRef
from harmonization.structural_mapper import map_condition, map_medication, map_observation
from harmonization.terminology_mapper import (
    map_condition_terminology,
    map_medication_terminology,
    map_observation_terminology,
)

SRC = SourceRef(source_type="ccda", source_file_ref="x.xml")


def test_known_alias_snomed_ct_maps_to_canonical_uri():
    record = ConditionRecord(source=SRC, code="105531004", code_system_raw="SNOMED CT", display="x")
    condition, _ = map_condition(record)
    condition, log = map_condition_terminology(condition, SRC)

    assert condition.code.coding[0].system == "http://snomed.info/sct"
    assert log[0].rule_applied == "lookup_table:known_code_system_alias"
    assert log[0].confidence == 1.0


def test_known_oid_loinc_maps_to_canonical_uri():
    record = ObservationRecord(source=SRC, code="4548-4", code_system_raw="2.16.840.1.113883.6.1", display="HbA1c", value_raw="5.81")
    obs, _ = map_observation(record)
    obs, log = map_observation_terminology(obs, SRC)

    assert obs.code.coding[0].system == "http://loinc.org"


def test_rxnorm_alias_case_insensitive():
    record = MedicationRecord(source=SRC, code="314076", code_system_raw="RXNORM", display="lisinopril")
    med, _ = map_medication(record)
    med, log = map_medication_terminology(med, SRC)

    assert med.medicationCodeableConcept.coding[0].system == "http://www.nlm.nih.gov/research/umls/rxnorm"


def test_already_canonical_uri_is_left_unchanged():
    record = ConditionRecord(source=SRC, code="105531004", code_system_raw="http://snomed.info/sct", display="x")
    condition, _ = map_condition(record)
    condition, log = map_condition_terminology(condition, SRC)

    assert condition.code.coding[0].system == "http://snomed.info/sct"
    assert log[0].rule_applied == "already_canonical"


def test_unmapped_local_code_system_is_flagged_not_guessed():
    """Hard case: a proprietary local code system this project has no
    lookup entry for -- must never be silently mapped to some guessed
    standard vocabulary."""
    record = ConditionRecord(source=SRC, code="LOCAL-9981", code_system_raw="LOCAL-EHR-PROBLEM-CODES", display="x")
    condition, _ = map_condition(record)
    condition, log = map_condition_terminology(condition, SRC)

    assert condition.code.coding[0].system == "LOCAL-EHR-PROBLEM-CODES"  # kept as-is, not overwritten with a guess
    assert log[0].rule_applied == "unmapped_local_code_system"
    assert log[0].confidence == 0.0
