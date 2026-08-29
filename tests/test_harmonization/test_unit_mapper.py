"""Phase 3c: unit_mapper.py -- UCUM units, HL7v2/CCDA date-time
normalization to ISO 8601, and coded booleans/nulls."""

import os

from common.config import CCDA_DOCS_DIR, HL7V2_FEEDS_DIR
from harmonization.unit_mapper import (
    dates_agree_at_day_precision,
    normalize_coded_boolean,
    normalize_datetime,
    normalize_unit,
)
from ingestion.ccda_parser import parse_ccda_file
from ingestion.hl7v2_parser import parse_hl7v2_file

# ---------------------------------------------------------------------------
# Units
# ---------------------------------------------------------------------------


def test_percent_unit_passes_through_as_already_ucum():
    unit, value, rule, confidence = normalize_unit("%", "5.81", "4548-4")
    assert unit == "%"
    assert rule == "lookup_table:ucum_alias"
    assert confidence == 1.0


def test_unit_not_in_alias_table_but_declared_ucum_by_source_is_trusted():
    """A FHIR-native source's Observation.valueQuantity.system already
    being http://unitsofmeasure.org means the unit is already valid UCUM
    -- even for a unit string (e.g. an uncommon lab's) not in this
    project's small curated alias table, it must not be flagged as
    unmapped just because the table doesn't happen to list it."""
    unit, value, rule, confidence = normalize_unit(
        "10*3/uL", "5.7653", "6690-2", unit_system_raw="http://unitsofmeasure.org"
    )
    assert unit == "10*3/uL"
    assert rule == "already_ucum"
    assert confidence == 1.0


def test_unit_not_in_alias_table_and_no_declared_system_is_flagged():
    """Same unmapped unit, but without a source-declared UCUM system
    (e.g. HL7v2, which has no unit-system field) -- must still be
    flagged, not silently trusted just because *some* sources are."""
    unit, value, rule, confidence = normalize_unit("10*3/uL", "5.7653", "6690-2")
    assert rule == "unmapped_unit"
    assert confidence == 0.0


def test_glucose_in_mmol_per_l_is_converted_to_canonical_mgdl():
    """Hard case: same analyte, different (both individually valid)
    unit -- must convert via a documented factor, not just relabel."""
    unit, value, rule, confidence = normalize_unit("mmol/L", "7.0", "2345-7")
    assert unit == "mg/dL"
    assert float(value) == 126.13
    assert rule == "documented_conversion_factor:glucose_mmoll_to_mgdl"
    assert confidence == 1.0


def test_unrecognized_unit_is_flagged_not_guessed():
    """Hard case: a unit this project has no mapping for."""
    unit, value, rule, confidence = normalize_unit("furlongs", "3", "unknown-code")
    assert rule == "unmapped_unit"
    assert confidence == 0.0


def test_missing_unit_is_flagged():
    unit, value, rule, confidence = normalize_unit("", "3", "some-code")
    assert rule == "no_unit_provided"
    assert confidence == 0.0


# ---------------------------------------------------------------------------
# Date/time
# ---------------------------------------------------------------------------


def test_fhir_datetime_is_passthrough():
    iso, rule, confidence = normalize_datetime("2026-06-30T05:21:51+06:00", "fhir")
    assert iso == "2026-06-30T05:21:51+06:00"
    assert rule == "already_iso8601"


def test_hl7_date_only_normalizes_to_iso_date():
    iso, rule, confidence = normalize_datetime("19710420", "hl7v2")
    assert iso == "1971-04-20"
    assert rule == "parsed:hl7_ts_date_only"
    assert confidence == 1.0


def test_hl7_full_timestamp_with_offset_normalizes_to_iso_datetime():
    iso, rule, confidence = normalize_datetime("19850312000000-0500", "hl7v2")
    assert iso == "1985-03-12T00:00:00-05:00"
    assert rule == "parsed:hl7_ts_datetime"


def test_unparseable_date_is_flagged_not_guessed():
    iso, rule, confidence = normalize_datetime("not-a-date", "hl7v2")
    assert rule == "unparseable_date_format"
    assert confidence == 0.0
    assert iso == "not-a-date"  # kept as-is, not silently coerced


def test_amber507_real_fixture_dob_precision_discrepancy_reconciles():
    """Hard case, real data: docs/fixture_discrepancies.md profile 3 --
    HL7v2 carries a full timestamp+offset DOB, CCDA a bare date, for the
    same underlying birth date. unit_mapper must recognize they agree at
    date precision despite the differing precision/format."""
    adt_path = os.path.join(HL7V2_FEEDS_DIR, "amber507_homenick806_adt_a01.hl7")
    ccda_path = os.path.join(CCDA_DOCS_DIR, "amber507_homenick806.xml")

    hl7_identity = parse_hl7v2_file(adt_path).identity
    ccda_identity = parse_ccda_file(ccda_path).identity

    assert hl7_identity.birth_date_raw != ccda_identity.birth_date_raw  # the discrepancy is real

    hl7_iso, hl7_rule, _ = normalize_datetime(hl7_identity.birth_date_raw, "hl7v2")
    ccda_iso, ccda_rule, _ = normalize_datetime(ccda_identity.birth_date_raw, "ccda")

    assert hl7_rule == "parsed:hl7_ts_datetime"
    assert ccda_rule == "parsed:hl7_ts_date_only"
    assert dates_agree_at_day_precision(hl7_iso, ccda_iso)


# ---------------------------------------------------------------------------
# Coded booleans / nulls
# ---------------------------------------------------------------------------


def test_coded_boolean_true_and_false():
    assert normalize_coded_boolean("Y") == (True, "lookup_table:coded_boolean", 1.0)
    assert normalize_coded_boolean("n") == (False, "lookup_table:coded_boolean", 1.0)


def test_hl7_explicit_null_literal_is_distinguished_from_absent_value():
    """Hard case: HL7v2's explicit-null convention ('""') means something
    different from a field that's simply not populated -- both resolve
    to None, but the rule logged must record which one actually
    happened."""
    explicit_null = normalize_coded_boolean('""')
    absent = normalize_coded_boolean("")

    assert explicit_null == (None, "hl7_explicit_null_literal", 1.0)
    assert absent == (None, "absent_value", 0.0)
    assert explicit_null[1] != absent[1]


def test_unrecognized_coded_value_is_flagged():
    value, rule, confidence = normalize_coded_boolean("MAYBE")
    assert value is None
    assert rule == "unrecognized_coded_boolean"
    assert confidence == 0.0
