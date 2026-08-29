"""Phase 3c: unit & value harmonization -- normalizes measurement units
to UCUM, date/time strings from HL7v2's TS format and CCDA's CDA date
format into ISO 8601 (FHIR's native format), and source-specific coded
booleans/nulls into a normalized tri-state.

HL7v2 and CCDA both use an HL7-v2-style timestamp: YYYYMMDD[HHMMSS[.S+]]
[+/-ZZZZ], with the time and offset optional -- so the *same instant*
can appear with different precision depending on which source recorded
it (see data/hl7v2_feeds/amber507_homenick806_adt_a01.hl7 vs
data/ccda_docs/amber507_homenick806.xml: HL7v2 carries a full
timestamp+offset, CCDA a bare date, for the same underlying DOB -- the
discrepancy Phase 0 deliberately built in for this module to reconcile).
"""

from __future__ import annotations

import re

from fhir.resources.R4B.observation import Observation

from common.models import SourceRef
from harmonization.harmonization_log import HarmonizationLogEntry

# ---------------------------------------------------------------------------
# Units -> UCUM
# ---------------------------------------------------------------------------

UCUM_UNIT_ALIASES = {
    "%": "%",
    "mg/dl": "mg/dL",
    "mg/dL": "mg/dL",
    "mmol/l": "mmol/L",
    "mmol/L": "mmol/L",
    "cm": "cm",
    "kg": "kg",
    "bpm": "/min",
    "beats/min": "/min",
}

# Analyte-specific conversion: this project's canonical unit for glucose
# is mg/dL (the conventional US-clinical unit, and what the FHIR/HL7v2
# fixture data already uses); a source recording glucose in mmol/L (the
# SI unit) needs an explicit, documented conversion factor -- inferring
# one would risk silently corrupting a clinical value, so this is
# deliberately narrow (one analyte) rather than a general unit-conversion
# engine.
GLUCOSE_LOINC_CODE = "2345-7"
GLUCOSE_CANONICAL_UNIT = "mg/dL"
GLUCOSE_MMOLL_TO_MGDL_FACTOR = 18.0182


UCUM_SYSTEM_URI = "http://unitsofmeasure.org"


def normalize_unit(
    raw_unit: str, raw_value: str, loinc_code: str = "", unit_system_raw: str = ""
) -> tuple[str, str, str, float]:
    """Returns (harmonized_unit, harmonized_value_str, rule_applied, confidence)."""
    key = (raw_unit or "").strip()
    if not key:
        return "", raw_value, "no_unit_provided", 0.0

    if loinc_code == GLUCOSE_LOINC_CODE and key.lower() == "mmol/l":
        try:
            converted = float(raw_value) * GLUCOSE_MMOLL_TO_MGDL_FACTOR
        except ValueError:
            return key, raw_value, "unmapped_unit", 0.0
        return GLUCOSE_CANONICAL_UNIT, f"{converted:.2f}", "documented_conversion_factor:glucose_mmoll_to_mgdl", 1.0

    if key.lower() in UCUM_UNIT_ALIASES:
        canonical = UCUM_UNIT_ALIASES[key.lower()]
        return canonical, raw_value, "lookup_table:ucum_alias", 1.0

    if unit_system_raw.strip().lower() == UCUM_SYSTEM_URI:
        # The source already declared this unit against the UCUM system
        # URI (e.g. a FHIR-native Observation.valueQuantity.system) --
        # trust it rather than rejecting anything absent from our small
        # alias table, which only exists to normalize sources (HL7v2,
        # CCDA) that don't declare a unit system at all.
        return key, raw_value, "already_ucum", 1.0

    return key, raw_value, "unmapped_unit", 0.0


def map_observation_unit(
    observation: Observation, raw_unit: str, source: SourceRef, unit_system_raw: str = ""
) -> tuple[Observation, list[HarmonizationLogEntry]]:
    if observation.valueQuantity is None:
        return observation, []

    loinc_code = observation.code.coding[0].code or "" if observation.code and observation.code.coding else ""
    raw_value = str(observation.valueQuantity.value) if observation.valueQuantity.value is not None else ""

    harmonized_unit, harmonized_value, rule, confidence = normalize_unit(raw_unit, raw_value, loinc_code, unit_system_raw)

    entry = HarmonizationLogEntry(
        stage="unit",
        source_type=source.source_type,
        source_file_ref=source.source_file_ref,
        resource_type="Observation",
        field="valueQuantity.unit",
        original_value=f"{raw_value} {raw_unit}".strip(),
        harmonized_value=f"{harmonized_value} {harmonized_unit}".strip(),
        rule_applied=rule,
        confidence=confidence,
    )

    if confidence > 0:
        observation.valueQuantity.unit = harmonized_unit or None
        observation.valueQuantity.code = harmonized_unit or None
        observation.valueQuantity.system = "http://unitsofmeasure.org" if harmonized_unit else None
        try:
            observation.valueQuantity.value = float(harmonized_value)
        except ValueError:
            pass

    return observation, [entry]


# ---------------------------------------------------------------------------
# Date/time -> ISO 8601
# ---------------------------------------------------------------------------

_HL7_TS_PATTERN = re.compile(
    r"^(?P<year>\d{4})(?P<month>\d{2})(?P<day>\d{2})"
    r"(?:(?P<hour>\d{2})(?P<minute>\d{2})(?P<second>\d{2})?)?"
    r"(?P<offset>[+-]\d{4})?$"
)


def normalize_datetime(raw_value: str, source_type: str) -> tuple[str, str, float]:
    """Returns (iso8601_value, rule_applied, confidence). Handles FHIR's
    native ISO 8601 (passthrough) and HL7v2/CCDA's shared TS-style format
    (YYYYMMDD[HHMMSS][+/-ZZZZ]), at whatever precision the source
    provided -- date-only in, date-only out; datetime in, datetime out.
    """
    if not raw_value:
        return "", "no_value_provided", 0.0

    if source_type == "fhir":
        # fhirclient/fhir.resources already parse FHIR's native ISO 8601
        # on the way in -- this is a passthrough, not a no-op default.
        return raw_value, "already_iso8601", 1.0

    match = _HL7_TS_PATTERN.match(raw_value.strip())
    if not match:
        return raw_value, "unparseable_date_format", 0.0

    parts = match.groupdict()
    date_part = f"{parts['year']}-{parts['month']}-{parts['day']}"
    if parts["hour"] is None:
        return date_part, "parsed:hl7_ts_date_only", 1.0

    time_part = f"{parts['hour']}:{parts['minute']}:{parts['second'] or '00'}"
    offset = parts["offset"]
    offset_part = f"{offset[:3]}:{offset[3:]}" if offset else "+00:00"
    return f"{date_part}T{time_part}{offset_part}", "parsed:hl7_ts_datetime", 1.0


def dates_agree_at_day_precision(iso_a: str, iso_b: str) -> bool:
    """Compares two ISO 8601 values (of possibly different precision) at
    date-only granularity -- what unit_mapper.py's job is: reconciling
    the *same* underlying date recorded with different precision, not
    inventing a fake time-of-day to make a strict string comparison
    pass."""
    return iso_a[:10] == iso_b[:10]


# ---------------------------------------------------------------------------
# Coded booleans / nulls
# ---------------------------------------------------------------------------

HL7_EXPLICIT_NULL_LITERAL = '""'

_TRUE_VALUES = {"y", "yes", "true", "t", "1"}
_FALSE_VALUES = {"n", "no", "false", "f", "0"}


def normalize_coded_boolean(raw_value: str) -> tuple[bool | None, str, float]:
    """Returns (value, rule_applied, confidence). HL7v2 represents an
    *explicitly asserted* null with the two-character literal '""' --
    distinct from a field that's simply absent/unpopulated, a distinction
    FHIR's plain-optional-field model doesn't have a direct equivalent
    for. Both normalize to Python None, but with different rules logged,
    so the log preserves which case actually happened."""
    if raw_value == HL7_EXPLICIT_NULL_LITERAL:
        return None, "hl7_explicit_null_literal", 1.0
    if not raw_value:
        return None, "absent_value", 0.0

    normalized = raw_value.strip().lower()
    if normalized in _TRUE_VALUES:
        return True, "lookup_table:coded_boolean", 1.0
    if normalized in _FALSE_VALUES:
        return False, "lookup_table:coded_boolean", 1.0
    return None, "unrecognized_coded_boolean", 0.0
