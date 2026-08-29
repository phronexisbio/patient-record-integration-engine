"""Phase 3a: structural_mapper.py -- shape mapping only, raw codes pass
through unchanged; FHIR-required status enums get a logged inference
when the source has no equivalent literal."""

from common.models import (
    ConditionRecord,
    EncounterRecord,
    MedicationRecord,
    ObservationRecord,
    PatientIdentity,
    SourceRef,
)
from harmonization.structural_mapper import (
    map_condition,
    map_encounter,
    map_medication,
    map_observation,
    map_patient_identity,
)

SRC = SourceRef(source_type="hl7v2", source_file_ref="x.hl7")


def test_map_patient_identity_preserves_raw_code_shape():
    identity = PatientIdentity(
        source=SRC, mrn="mrn-1", ssn="999-11-2222", family_name="Hartmann983",
        given_names=["Arnold338"], gender_raw="M", birth_date_raw="19710420",
        address_line="580 Kihn Pathway", city="Wilbraham", state="MA", postal_code="01095",
    )
    patient, log = map_patient_identity(identity)

    assert patient.name[0].family == "Hartmann983"
    assert patient.gender == "male"
    assert patient.identifier[0].value == "mrn-1"
    assert len(log) > 0
    assert all(e.resource_type == "Patient" for e in log)


def test_map_condition_keeps_raw_code_and_system_unchanged():
    record = ConditionRecord(source=SRC, code="105531004", code_system_raw="SNOMED CT", display="Housing unsatisfactory")
    condition, log = map_condition(record)

    assert condition.code.coding[0].code == "105531004"
    assert condition.code.coding[0].system == "SNOMED CT"  # terminology_mapper's job to canonicalize, not this stage's
    assert log[0].stage == "structural"


def test_map_medication_passes_through_explicit_status():
    record = MedicationRecord(source=SRC, code="314076", code_system_raw="RxNorm", display="lisinopril", status_raw="completed")
    med, log = map_medication(record)

    assert med.status == "completed"
    status_entry = next(e for e in log if e.field == "status")
    assert status_entry.rule_applied == "passthrough:status_raw"
    assert status_entry.confidence == 1.0


def test_map_medication_infers_completed_status_for_dispense_event_with_no_status():
    """Hard case: an HL7v2 RDS^O13 pharmacy fill carries no order status
    at all -- structural_mapper must infer one (dispensed implies
    completed) and log it as an inference, not silently default without
    a trace."""
    record = MedicationRecord(
        source=SRC, code="314076", code_system_raw="RXNORM", display="lisinopril",
        status_raw="", dispense_date_raw="20260827120000-0500", dispensed_quantity_raw="30",
    )
    med, log = map_medication(record)

    assert med.status == "completed"
    status_entry = next(e for e in log if e.field == "status")
    assert status_entry.rule_applied == "inferred:dispense_event_implies_completed"
    assert status_entry.confidence < 1.0


def test_map_medication_with_no_status_and_no_dispense_info_flags_unknown():
    """Hard case: genuinely no information to infer status from -- must
    be flagged (confidence 0.0), not guessed."""
    record = MedicationRecord(source=SRC, code="314076", code_system_raw="RxNorm", display="lisinopril")
    med, log = map_medication(record)

    assert med.status == "unknown"
    status_entry = next(e for e in log if e.field == "status")
    assert status_entry.confidence == 0.0


def test_map_observation_maps_known_hl7v2_status_code():
    record = ObservationRecord(source=SRC, code="4548-4", code_system_raw="LN", display="HbA1c", value_raw="5.81", unit_raw="%", status_raw="F")
    obs, log = map_observation(record)

    assert obs.status == "final"
    status_entry = next(e for e in log if e.field == "status")
    assert status_entry.rule_applied == "lookup_table:hl7v2_obx11_result_status"


def test_map_observation_passes_through_already_valid_fhir_status_without_a_lookup():
    """A FHIR-native source's status ("final", "preliminary", ...) is
    already a valid FHIR literal -- it must pass straight through rather
    than fail the HL7v2-single-letter lookup and get flagged as unknown
    just because it isn't a single-letter OBX-11 code."""
    fhir_source = SourceRef(source_type="fhir", source_file_ref="http://x/Observation/1")
    record = ObservationRecord(source=fhir_source, code="8302-2", code_system_raw="http://loinc.org", display="Body Height", value_raw="181.4", unit_raw="cm", status_raw="final")
    obs, log = map_observation(record)

    assert obs.status == "final"
    status_entry = next(e for e in log if e.field == "status")
    assert status_entry.rule_applied == "passthrough:already_valid_fhir_status"
    assert status_entry.confidence == 1.0


def test_map_observation_with_unrecognized_status_flags_unknown():
    """Hard case: a status code this project has no mapping for."""
    record = ObservationRecord(source=SRC, code="4548-4", code_system_raw="LN", display="HbA1c", value_raw="5.81", status_raw="Q")
    obs, log = map_observation(record)

    assert obs.status == "unknown"
    status_entry = next(e for e in log if e.field == "status")
    assert status_entry.confidence == 0.0


def test_map_encounter_shape():
    record = EncounterRecord(source=SRC, encounter_id="enc-1", class_or_type_raw="I")
    encounter, log = map_encounter(record)

    assert encounter.class_fhir.code == "I"
    assert log[0].resource_type == "Encounter"
