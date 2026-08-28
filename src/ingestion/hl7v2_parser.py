"""Parses HL7v2 ADT (admit/discharge/transfer), ORU (lab result), and
RDS (pharmacy dispense) messages into the common intermediate
representation (src/common/models.py).

Per docs/BUILD_PLAN.md Phase 1, this module is deliberately "dumb": it
extracts whatever the message encodes -- a raw LOINC-or-not code, a raw
unit, a raw HL7 TS timestamp -- without normalizing any of it.
Terminology/unit/date normalization is src/harmonization/'s job.

HL7v2's wire format uses \\r (not \\n) as the segment terminator, so
callers reading a fixture file for this module must open it with
``newline=""`` -- otherwise Python's universal-newlines text mode
silently rewrites every segment terminator to \\n and hl7apy's parser
misreads the message (see tests/test_ingestion/test_hl7v2_parser.py).
"""

from __future__ import annotations

from hl7apy.core import Message
from hl7apy.parser import parse_message

from common.models import (
    EncounterRecord,
    IngestedPatientRecord,
    MedicationRecord,
    ObservationRecord,
    PatientIdentity,
    SourceRef,
)


def read_hl7v2_file(path: str) -> str:
    with open(path, encoding="utf-8", newline="") as fh:
        return fh.read()


def parse_hl7v2_message(content: str) -> Message:
    return parse_message(content, find_groups=True)


def _identity_from_pid(pid, source: SourceRef) -> PatientIdentity:
    address = pid.pid_11
    return PatientIdentity(
        source=source,
        mrn=pid.pid_3.value or None,
        ssn=pid.pid_19.value or None,
        family_name=pid.pid_5.pid_5_1.value,
        given_names=[c.value for c in (pid.pid_5.pid_5_2, pid.pid_5.pid_5_3) if c.value],
        gender_raw=pid.pid_8.value,
        birth_date_raw=pid.pid_7.value,
        address_line=address.pid_11_1.value,
        city=address.pid_11_3.value,
        state=address.pid_11_4.value,
        postal_code=address.pid_11_5.value,
        phone=pid.pid_13.value,
    )


def parse_adt_a01(content: str, source_file_ref: str) -> IngestedPatientRecord:
    msg = parse_hl7v2_message(content)
    source = SourceRef(source_type="hl7v2", source_file_ref=source_file_ref, message_or_document_id=msg.msh.msh_10.value)

    identity = _identity_from_pid(msg.pid, source)

    encounter = EncounterRecord(
        source=source,
        encounter_id=msg.pv1.pv1_19.value,
        class_or_type_raw=msg.pv1.pv1_2.value,
        period_start_raw=msg.evn.evn_2.value,
        status_raw=msg.evn.evn_1.value,
    )

    return IngestedPatientRecord(identity=identity, encounters=[encounter])


def parse_oru_r01(content: str, source_file_ref: str) -> IngestedPatientRecord:
    msg = parse_hl7v2_message(content)
    source = SourceRef(source_type="hl7v2", source_file_ref=source_file_ref, message_or_document_id=msg.msh.msh_10.value)

    patient_result = msg.oru_r01_patient_result
    identity = _identity_from_pid(patient_result.oru_r01_patient.pid, source)

    order_observation = patient_result.oru_r01_order_observation
    obx = order_observation.oru_r01_observation.obx
    observation = ObservationRecord(
        source=source,
        code=obx.obx_3.obx_3_1.value,
        code_system_raw=obx.obx_3.obx_3_3.value,
        display=obx.obx_3.obx_3_2.value,
        value_raw=obx.obx_5.value,
        unit_raw=obx.obx_6.value,
        effective_datetime_raw=order_observation.obr.obr_7.value,
        status_raw=obx.obx_11.value,
    )

    return IngestedPatientRecord(identity=identity, observations=[observation])


def parse_rds_o13(content: str, source_file_ref: str) -> IngestedPatientRecord:
    msg = parse_hl7v2_message(content)
    source = SourceRef(source_type="hl7v2", source_file_ref=source_file_ref, message_or_document_id=msg.msh.msh_10.value)

    identity = _identity_from_pid(msg.rds_o13_patient.pid, source)

    rxd = msg.rds_o13_order.rxd
    medication = MedicationRecord(
        source=source,
        code=rxd.rxd_2.rxd_2_1.value,
        code_system_raw=rxd.rxd_2.rxd_2_3.value,
        display=rxd.rxd_2.rxd_2_2.value,
        dispense_date_raw=rxd.rxd_3.value,
        dispensed_quantity_raw=rxd.rxd_4.value,
    )

    return IngestedPatientRecord(identity=identity, medications=[medication])


_PARSERS_BY_MESSAGE_TYPE = {
    "ADT_A01": parse_adt_a01,
    "ORU_R01": parse_oru_r01,
    "RDS_O13": parse_rds_o13,
}


def parse_hl7v2_file(path: str) -> IngestedPatientRecord:
    """Dispatches to the right parser based on the message's own
    structure name (MSH-9), so callers don't need to know the message
    type up front."""
    content = read_hl7v2_file(path)
    msg = parse_hl7v2_message(content)
    parser = _PARSERS_BY_MESSAGE_TYPE.get(msg.name)
    if parser is None:
        raise ValueError(f"Unsupported HL7v2 message type: {msg.name}")
    return parser(content, source_file_ref=path)
