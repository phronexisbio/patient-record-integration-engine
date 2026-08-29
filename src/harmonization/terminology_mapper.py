"""Phase 3b: terminology harmonization -- normalizes clinical codes'
system identifiers into standard vocabularies (SNOMED CT for conditions,
LOINC for lab observations, RxNorm for medications, ICD-10 where a
source uses it). Operates on the FHIR resources structural_mapper.py
produces, which carry each source's raw code-system string verbatim.

Where a source's code-system string is a known alias or OID for a
standard vocabulary, the mapping comes from CODE_SYSTEM_ALIASES (an
explicit lookup table -- confidence 1.0, per Section 0's requirement
that every terminology mapping log its source). Where it is not
recognized -- a local/proprietary code system this project has no
mapping for -- the system is left as-is and the decision is logged with
confidence 0.0 and rule "unmapped_local_code_system", never silently
guessed at.
"""

from __future__ import annotations

from fhir.resources.R4B.condition import Condition
from fhir.resources.R4B.medicationrequest import MedicationRequest
from fhir.resources.R4B.observation import Observation

from common.models import SourceRef
from harmonization.harmonization_log import HarmonizationLogEntry

CODE_SYSTEM_ALIASES = {
    "snomed ct": "http://snomed.info/sct",
    "2.16.840.1.113883.6.96": "http://snomed.info/sct",  # SNOMED CT OID
    "ln": "http://loinc.org",
    "loinc": "http://loinc.org",
    "2.16.840.1.113883.6.1": "http://loinc.org",  # LOINC OID
    "rxnorm": "http://www.nlm.nih.gov/research/umls/rxnorm",
    "2.16.840.1.113883.6.88": "http://www.nlm.nih.gov/research/umls/rxnorm",  # RxNorm OID
    "icd-10": "http://hl7.org/fhir/sid/icd-10",
    "icd-10-cm": "http://hl7.org/fhir/sid/icd-10-cm",
    "2.16.840.1.113883.6.90": "http://hl7.org/fhir/sid/icd-10-cm",  # ICD-10-CM OID
}


def _is_canonical_uri(system: str) -> bool:
    return system.startswith("http://") or system.startswith("https://") or system.startswith("urn:")


def _normalize_system(raw_system: str) -> tuple[str, str, float]:
    """Returns (canonical_system, rule_applied, confidence)."""
    key = (raw_system or "").strip().lower()
    if key in CODE_SYSTEM_ALIASES:
        return CODE_SYSTEM_ALIASES[key], "lookup_table:known_code_system_alias", 1.0
    if raw_system and _is_canonical_uri(raw_system):
        return raw_system, "already_canonical", 1.0
    return raw_system, "unmapped_local_code_system", 0.0


def _normalize_coding_system(
    coding, resource_type: str, source: SourceRef
) -> HarmonizationLogEntry:
    original_system = coding.system or ""
    canonical_system, rule, confidence = _normalize_system(original_system)
    coding.system = canonical_system or None

    return HarmonizationLogEntry(
        stage="terminology",
        source_type=source.source_type,
        source_file_ref=source.source_file_ref,
        resource_type=resource_type,
        field="code.system",
        original_value=original_system or "(absent)",
        harmonized_value=canonical_system or "(unresolved)",
        rule_applied=rule,
        confidence=confidence,
    )


def map_condition_terminology(condition: Condition, source: SourceRef) -> tuple[Condition, list[HarmonizationLogEntry]]:
    coding = condition.code.coding[0]
    entry = _normalize_coding_system(coding, "Condition", source)
    return condition, [entry]


def map_observation_terminology(observation: Observation, source: SourceRef) -> tuple[Observation, list[HarmonizationLogEntry]]:
    coding = observation.code.coding[0]
    entry = _normalize_coding_system(coding, "Observation", source)
    return observation, [entry]


def map_medication_terminology(
    medication_request: MedicationRequest, source: SourceRef
) -> tuple[MedicationRequest, list[HarmonizationLogEntry]]:
    coding = medication_request.medicationCodeableConcept.coding[0]
    entry = _normalize_coding_system(coding, "MedicationRequest", source)
    return medication_request, [entry]
