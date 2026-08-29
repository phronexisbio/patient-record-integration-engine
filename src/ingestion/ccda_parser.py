"""Parses CCDA (Consolidated CDA) XML documents into the common
intermediate representation (src/common/models.py).

Per docs/BUILD_PLAN.md Phase 1, this module is deliberately "dumb": it
extracts whatever the document encodes -- a raw SNOMED-or-not code, a raw
status string, a raw CDA date -- without normalizing any of it.
Terminology/unit/date normalization is src/harmonization/'s job.

Sections are located by their standard LOINC section code (e.g. 11450-4
for Problems) rather than by position, per the CCDA/C-CDA convention --
this is more robust than assuming section order and matches how a real
CCDA consumer would locate them.
"""

from __future__ import annotations

from lxml import etree

from common.models import (
    ConditionRecord,
    EncounterRecord,
    IngestedPatientRecord,
    MedicationRecord,
    PatientIdentity,
    SourceRef,
)

NS = {"v3": "urn:hl7-org:v3"}

SSN_ROOT = "2.16.840.1.113883.4.1"

SECTION_CODES = {
    "problems": "11450-4",
    "medications": "10160-0",
    "allergies": "48765-2",
    "encounters": "46240-8",
}


def _text(element, path: str, ns=NS) -> str:
    found = element.find(path, ns)
    return found.text if found is not None and found.text else ""


def _attr(element, path: str, attr: str, ns=NS) -> str:
    found = element.find(path, ns)
    return found.get(attr, "") if found is not None else ""


def _section_by_code(root, code: str):
    # lxml's simplified find()/findall() mini-language doesn't support a
    # nested attribute predicate like section[code[@code=...]] -- full
    # XPath (via .xpath()) is needed here.
    matches = root.xpath(f'.//v3:section[v3:code[@code="{code}"]]', namespaces=NS)
    return matches[0] if matches else None


def _parse_identity(root, source: SourceRef) -> PatientIdentity:
    patient_role = root.find("v3:recordTarget/v3:patientRole", NS)

    mrn = None
    ssn = None
    for id_el in patient_role.findall("v3:id", NS):
        root_oid = id_el.get("root", "")
        if root_oid == SSN_ROOT:
            ssn = id_el.get("extension") or None
        elif mrn is None:
            mrn = id_el.get("extension") or None

    given = _text(patient_role, "v3:patient/v3:name/v3:given")
    family = _text(patient_role, "v3:patient/v3:name/v3:family")
    gender_raw = _attr(patient_role, "v3:patient/v3:administrativeGenderCode", "code")
    birth_date_raw = _attr(patient_role, "v3:patient/v3:birthTime", "value")

    addr = patient_role.find("v3:addr", NS)
    address_line = _text(addr, "v3:streetAddressLine") if addr is not None else ""
    city = _text(addr, "v3:city") if addr is not None else ""
    state = _text(addr, "v3:state") if addr is not None else ""
    postal_code = _text(addr, "v3:postalCode") if addr is not None else ""

    telecom = patient_role.find("v3:telecom", NS)
    phone = telecom.get("value", "").removeprefix("tel:") if telecom is not None else ""

    return PatientIdentity(
        source=source,
        mrn=mrn,
        ssn=ssn,
        family_name=family,
        given_names=[given] if given else [],
        gender_raw=gender_raw,
        birth_date_raw=birth_date_raw,
        address_line=address_line,
        city=city,
        state=state,
        postal_code=postal_code,
        phone=phone,
    )


def _entry_source(source: SourceRef, resource_kind: str, index: int) -> SourceRef:
    """Per-entry source_file_ref, discriminated by position within its
    section -- a CCDA document can carry multiple entries per section
    (e.g. several problems), and each needs its own stable
    provenance/upsert key (src/assembly/provenance.py), not one shared
    across the whole document."""
    return SourceRef(
        source_type=source.source_type,
        source_file_ref=f"{source.source_file_ref}#{resource_kind}[{index}]",
        message_or_document_id=source.message_or_document_id,
    )


def _parse_conditions(root, source: SourceRef) -> list[ConditionRecord]:
    section = _section_by_code(root, SECTION_CODES["problems"])
    if section is None:
        return []
    conditions = []
    for index, value_el in enumerate(section.findall(".//v3:entry//v3:observation/v3:value", NS)):
        onset = section.find(".//v3:entry//v3:observation/v3:effectiveTime/v3:low", NS)
        conditions.append(
            ConditionRecord(
                source=_entry_source(source, "Condition", index),
                code=value_el.get("code", ""),
                code_system_raw=value_el.get("codeSystemName") or value_el.get("codeSystem", ""),
                display=value_el.get("displayName", ""),
                onset_date_raw=onset.get("value", "") if onset is not None else "",
            )
        )
    return conditions


def _parse_medications(root, source: SourceRef) -> list[MedicationRecord]:
    section = _section_by_code(root, SECTION_CODES["medications"])
    if section is None:
        return []
    medications = []
    for index, sa in enumerate(section.findall(".//v3:entry//v3:substanceAdministration", NS)):
        material = sa.find(".//v3:consumable//v3:manufacturedMaterial/v3:code", NS)
        if material is None:
            continue
        status = sa.find("v3:statusCode", NS)
        onset = sa.find("v3:effectiveTime/v3:low", NS)
        medications.append(
            MedicationRecord(
                source=_entry_source(source, "MedicationRequest", index),
                code=material.get("code", ""),
                code_system_raw=material.get("codeSystemName") or material.get("codeSystem", ""),
                display=material.get("displayName", ""),
                status_raw=status.get("code", "") if status is not None else "",
                authored_on_raw=onset.get("value", "") if onset is not None else "",
            )
        )
    return medications


def _parse_encounters(root, source: SourceRef) -> list[EncounterRecord]:
    section = _section_by_code(root, SECTION_CODES["encounters"])
    if section is None:
        return []
    encounters = []
    for index, enc in enumerate(section.findall(".//v3:entry//v3:encounter", NS)):
        code = enc.find("v3:code", NS)
        effective_time = enc.find("v3:effectiveTime", NS)
        id_el = enc.find("v3:id", NS)
        encounters.append(
            EncounterRecord(
                source=_entry_source(source, "Encounter", index),
                encounter_id=id_el.get("root", "") if id_el is not None else "",
                class_or_type_raw=code.get("displayName", "") if code is not None else "",
                period_start_raw=effective_time.get("value", "") if effective_time is not None else "",
            )
        )
    return encounters


def parse_ccda_file(path: str) -> IngestedPatientRecord:
    tree = etree.parse(path)
    root = tree.getroot()
    source = SourceRef(source_type="ccda", source_file_ref=path, message_or_document_id=_attr(root, "v3:id", "root"))

    return IngestedPatientRecord(
        identity=_parse_identity(root, source),
        conditions=_parse_conditions(root, source),
        medications=_parse_medications(root, source),
        encounters=_parse_encounters(root, source),
    )
