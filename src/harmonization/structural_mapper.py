"""Phase 3a: structural harmonization -- maps each source's intermediate
representation (src/common/models.py) into FHIR R4 resource *shapes*.
This is field-to-field mapping only (HL7v2 PID-5 -> FHIR Patient.name,
etc.) -- it does not touch clinical vocabulary (that's
terminology_mapper.py) or units/dates (that's unit_mapper.py). Every
resource this module builds carries its raw code/system/status values
through unchanged; downstream stages normalize them.

The one exception is populating FHIR's *required* status enums
(MedicationRequest.status, Observation.status) when a source's status
representation isn't already a literal FHIR value -- that's a schema-
shape concern (FHIR requires one of a fixed set of literals to be
structurally valid at all), not a clinical-vocabulary concern, so it
lives here rather than in terminology_mapper.py. Every such inference is
logged with confidence < 1.0 since it's a default, not a source-stated
fact.
"""

from __future__ import annotations

from fhir.resources.R4B.address import Address
from fhir.resources.R4B.codeableconcept import CodeableConcept
from fhir.resources.R4B.coding import Coding
from fhir.resources.R4B.condition import Condition
from fhir.resources.R4B.encounter import Encounter
from fhir.resources.R4B.humanname import HumanName
from fhir.resources.R4B.identifier import Identifier
from fhir.resources.R4B.medicationrequest import MedicationRequest
from fhir.resources.R4B.observation import Observation
from fhir.resources.R4B.patient import Patient
from fhir.resources.R4B.quantity import Quantity
from fhir.resources.R4B.reference import Reference

from common.models import (
    ConditionRecord,
    EncounterRecord,
    MedicationRecord,
    ObservationRecord,
    PatientIdentity,
)
from harmonization.harmonization_log import HarmonizationLogEntry

# HL7v2's PID-8 admin sex values -> FHIR Patient.gender.
GENDER_MAP = {"M": "male", "F": "female", "O": "other", "U": "unknown"}

# Observation.status is FHIR-required; HL7v2 OBX-11 result-status codes
# don't share FHIR's literal vocabulary, so this is a structural
# (schema-conformance) lookup, not a terminology one.
OBX_STATUS_MAP = {
    "F": "final",
    "P": "preliminary",
    "C": "corrected",
    "X": "cancelled",
}

# FHIR's own Observation.status value set -- a FHIR-native source (or any
# source that already happens to use FHIR's literals, as CCDA's ActStatus
# codes sometimes coincidentally do) needs no lookup at all.
VALID_FHIR_OBSERVATION_STATUSES = {
    "registered", "preliminary", "final", "amended",
    "corrected", "cancelled", "entered-in-error", "unknown",
}


def _subject_reference(mrn: str | None) -> Reference:
    return Reference(reference=f"Patient/{mrn or 'unknown'}")


def map_patient_identity(identity: PatientIdentity) -> tuple[Patient, list[HarmonizationLogEntry]]:
    log: list[HarmonizationLogEntry] = []
    source = identity.source

    def _log(field: str, original: str, harmonized: str, rule: str, confidence: float = 1.0) -> None:
        log.append(
            HarmonizationLogEntry(
                stage="structural",
                source_type=source.source_type,
                source_file_ref=source.source_file_ref,
                resource_type="Patient",
                field=field,
                original_value=str(original),
                harmonized_value=str(harmonized),
                rule_applied=rule,
                confidence=confidence,
            )
        )

    identifiers = []
    if identity.mrn:
        identifiers.append(Identifier(system="urn:patient-record-integration-engine:mrn", value=identity.mrn))
        _log("identifier[mrn]", identity.mrn, identity.mrn, "field_rename:mrn->Patient.identifier")
    if identity.ssn:
        identifiers.append(Identifier(system="http://hl7.org/fhir/sid/us-ssn", value=identity.ssn))
        _log("identifier[ssn]", identity.ssn, identity.ssn, "field_rename:ssn->Patient.identifier")

    gender = GENDER_MAP.get(identity.gender_raw.upper(), identity.gender_raw.lower() or "unknown")
    if identity.gender_raw.upper() in GENDER_MAP:
        _log("gender", identity.gender_raw, gender, "lookup_table:hl7v2_admin_sex", 1.0)
    else:
        _log("gender", identity.gender_raw, gender, "passthrough_or_default", 1.0 if identity.gender_raw else 0.0)

    name = HumanName(family=identity.family_name, given=list(identity.given_names))
    _log("name", f"{identity.family_name}, {identity.given_names}", str(name.model_dump()), "field_rename:name")

    address = None
    if identity.address_line or identity.city:
        address = Address(
            line=[identity.address_line] if identity.address_line else None,
            city=identity.city or None,
            state=identity.state or None,
            postalCode=identity.postal_code or None,
        )
        _log("address", identity.address_line, str(address.model_dump()), "field_rename:address")

    patient = Patient(
        identifier=identifiers or None,
        name=[name],
        gender=gender,
        birthDate=None,  # normalized by unit_mapper.py (Phase 3c) -- structural stage keeps the raw string in the log only
        address=[address] if address else None,
    )
    _log("birthDate", identity.birth_date_raw, "(pending unit/date normalization)", "deferred_to_unit_mapper", 1.0)

    return patient, log


def map_condition(record: ConditionRecord) -> tuple[Condition, list[HarmonizationLogEntry]]:
    coding = Coding(system=record.code_system_raw or None, code=record.code or None, display=record.display or None)
    condition = Condition(
        subject=_subject_reference(None),
        code=CodeableConcept(coding=[coding], text=record.display or None),
    )

    entry = HarmonizationLogEntry(
        stage="structural",
        source_type=record.source.source_type,
        source_file_ref=record.source.source_file_ref,
        resource_type="Condition",
        field="code",
        original_value=f"{record.code} ({record.code_system_raw})",
        harmonized_value=f"Condition.code.coding[0]={record.code}",
        rule_applied="field_rename:code->Condition.code",
        confidence=1.0,
    )
    return condition, [entry]


def map_medication(record: MedicationRecord) -> tuple[MedicationRequest, list[HarmonizationLogEntry]]:
    log: list[HarmonizationLogEntry] = []

    status = record.status_raw.lower() if record.status_raw else ""
    rule = "passthrough:status_raw"
    confidence = 1.0
    if not status:
        if record.dispensed_quantity_raw or record.dispense_date_raw:
            # An HL7v2 pharmacy-fill (RDS^O13) event carries no order
            # status at all -- the fill having happened at all implies
            # the order it fulfilled was completed.
            status = "completed"
            rule = "inferred:dispense_event_implies_completed"
            confidence = 0.7
        else:
            status = "unknown"
            rule = "default:no_status_available"
            confidence = 0.0

    log.append(
        HarmonizationLogEntry(
            stage="structural",
            source_type=record.source.source_type,
            source_file_ref=record.source.source_file_ref,
            resource_type="MedicationRequest",
            field="status",
            original_value=record.status_raw or "(absent)",
            harmonized_value=status,
            rule_applied=rule,
            confidence=confidence,
        )
    )

    coding = Coding(system=record.code_system_raw or None, code=record.code or None, display=record.display or None)
    medication_request = MedicationRequest(
        status=status,
        intent="order",
        subject=_subject_reference(None),
        medicationCodeableConcept=CodeableConcept(coding=[coding], text=record.display or None),
    )

    log.append(
        HarmonizationLogEntry(
            stage="structural",
            source_type=record.source.source_type,
            source_file_ref=record.source.source_file_ref,
            resource_type="MedicationRequest",
            field="medicationCodeableConcept",
            original_value=f"{record.code} ({record.code_system_raw})",
            harmonized_value=f"MedicationRequest.medicationCodeableConcept.coding[0]={record.code}",
            rule_applied="field_rename:code->MedicationRequest.medicationCodeableConcept",
            confidence=1.0,
        )
    )

    return medication_request, log


def map_observation(record: ObservationRecord) -> tuple[Observation, list[HarmonizationLogEntry]]:
    log: list[HarmonizationLogEntry] = []

    if record.status_raw in VALID_FHIR_OBSERVATION_STATUSES:
        status = record.status_raw
        rule = "passthrough:already_valid_fhir_status"
        confidence = 1.0
    else:
        status = OBX_STATUS_MAP.get(record.status_raw.upper()) if record.status_raw else None
        if status is None:
            status = "unknown"
            rule = "default:unrecognized_status" if record.status_raw else "default:no_status_available"
            confidence = 0.0
        else:
            rule = "lookup_table:hl7v2_obx11_result_status"
            confidence = 1.0

    log.append(
        HarmonizationLogEntry(
            stage="structural",
            source_type=record.source.source_type,
            source_file_ref=record.source.source_file_ref,
            resource_type="Observation",
            field="status",
            original_value=record.status_raw or "(absent)",
            harmonized_value=status,
            rule_applied=rule,
            confidence=confidence,
        )
    )

    coding = Coding(system=record.code_system_raw or None, code=record.code or None, display=record.display or None)
    value_quantity = None
    if record.value_raw:
        try:
            value_quantity = Quantity(value=float(record.value_raw), unit=record.unit_raw or None)
        except ValueError:
            value_quantity = None

    observation = Observation(
        status=status,
        code=CodeableConcept(coding=[coding], text=record.display or None),
        valueQuantity=value_quantity,
    )

    log.append(
        HarmonizationLogEntry(
            stage="structural",
            source_type=record.source.source_type,
            source_file_ref=record.source.source_file_ref,
            resource_type="Observation",
            field="code",
            original_value=f"{record.code} ({record.code_system_raw})",
            harmonized_value=f"Observation.code.coding[0]={record.code}",
            rule_applied="field_rename:code->Observation.code",
            confidence=1.0,
        )
    )

    return observation, log


def map_encounter(record: EncounterRecord) -> tuple[Encounter, list[HarmonizationLogEntry]]:
    class_coding = Coding(
        system="http://terminology.hl7.org/CodeSystem/v3-ActCode",
        code=record.class_or_type_raw or "AMB",
        display=record.class_or_type_raw or None,
    )
    encounter = Encounter(status="unknown", class_fhir=class_coding, subject=_subject_reference(None))

    entry = HarmonizationLogEntry(
        stage="structural",
        source_type=record.source.source_type,
        source_file_ref=record.source.source_file_ref,
        resource_type="Encounter",
        field="class",
        original_value=record.class_or_type_raw or "(absent)",
        harmonized_value=record.class_or_type_raw or "AMB",
        rule_applied="field_rename:class_or_type_raw->Encounter.class",
        confidence=1.0 if record.class_or_type_raw else 0.0,
    )
    return encounter, [entry]
