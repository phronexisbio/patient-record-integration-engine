"""The common intermediate representation (IR) produced by every ingestion
parser (src/ingestion/*.py) and consumed by the harmonization module
(src/harmonization/*.py).

Per docs/BUILD_PLAN.md Phase 1: ingestion is "dumb" -- it extracts
whatever the source encodes (a raw code, a raw unit, a raw date string)
without normalizing it. Structural, terminology, unit, and conflict
normalization happen exclusively in src/harmonization/. That is what makes
these plain dataclasses rather than validated fhir.resources models:
source data may be incomplete, locally coded, or malformed in ways that
would fail FHIR validation, and ingestion must still capture it faithfully
(and log the failure downstream) rather than silently drop or coerce it.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class SourceRef:
    """Provenance pointer back to the exact source artifact a record came
    from -- carried through harmonization and assembly (Phase 3e, Phase
    4's provenance.py) so every downstream fact is traceable to its
    origin."""

    source_type: str  # "hl7v2" | "ccda" | "fhir"
    source_file_ref: str  # file path, or "<base_url>#<resource_type>/<id>" for FHIR
    message_or_document_id: str | None = None


@dataclass
class PatientIdentity:
    source: SourceRef
    mrn: str | None
    ssn: str | None
    family_name: str
    given_names: list[str]
    gender_raw: str  # as encoded by the source (e.g. HL7v2 "M", FHIR "male")
    birth_date_raw: str  # as encoded by the source, unparsed (Phase 3c normalizes)
    address_line: str = ""
    city: str = ""
    state: str = ""
    postal_code: str = ""
    phone: str = ""


@dataclass
class ConditionRecord:
    source: SourceRef
    code: str
    code_system_raw: str  # e.g. "SNOMED CT", "2.16.840.1.113883.6.96", or a local code system name
    display: str
    onset_date_raw: str = ""
    status_raw: str = ""


@dataclass
class MedicationRecord:
    source: SourceRef
    code: str
    code_system_raw: str
    display: str
    status_raw: str = ""
    authored_on_raw: str = ""
    dispense_date_raw: str = ""
    dispensed_quantity_raw: str = ""


@dataclass
class ObservationRecord:
    source: SourceRef
    code: str
    code_system_raw: str
    display: str
    value_raw: str
    unit_raw: str = ""
    unit_system_raw: str = ""  # e.g. "http://unitsofmeasure.org" when the source already declares UCUM
    effective_datetime_raw: str = ""
    status_raw: str = ""


@dataclass
class EncounterRecord:
    source: SourceRef
    encounter_id: str
    class_or_type_raw: str = ""
    period_start_raw: str = ""
    period_end_raw: str = ""
    status_raw: str = ""


@dataclass
class IngestedPatientRecord:
    """One parser's-eye view of a single patient. Multiple
    IngestedPatientRecord instances (one per source) for the "same" real
    patient are what identity_resolution (Phase 2) links together and
    harmonization (Phase 3) reconciles."""

    identity: PatientIdentity
    conditions: list[ConditionRecord] = field(default_factory=list)
    medications: list[MedicationRecord] = field(default_factory=list)
    observations: list[ObservationRecord] = field(default_factory=list)
    encounters: list[EncounterRecord] = field(default_factory=list)
