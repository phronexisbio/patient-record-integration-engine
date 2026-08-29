"""Phase 2: deterministic_match.py -- exact match on MRN or SSN only."""

from common.models import PatientIdentity, SourceRef
from identity_resolution.deterministic_match import match_deterministic


def _identity(mrn=None, ssn=None, family="Doe", given="Jane"):
    return PatientIdentity(
        source=SourceRef(source_type="test", source_file_ref="x"),
        mrn=mrn,
        ssn=ssn,
        family_name=family,
        given_names=[given],
        gender_raw="F",
        birth_date_raw="1990-01-01",
    )


def test_matching_mrn_is_exact_match():
    a = _identity(mrn="abc-123")
    b = _identity(mrn="abc-123")
    result = match_deterministic(a, b)
    assert result.is_exact_match
    assert result.matched_on == ["mrn"]


def test_matching_full_ssn_is_exact_match():
    a = _identity(ssn="999-12-3456")
    b = _identity(ssn="999-12-3456")
    result = match_deterministic(a, b)
    assert result.is_exact_match
    assert result.matched_on == ["ssn_full"]


def test_matching_ssn_last4_only_is_still_exact_match():
    a = _identity(ssn="999-12-3456")
    b = _identity(ssn="XXX-XX-3456")
    result = match_deterministic(a, b)
    assert result.is_exact_match
    assert result.matched_on == ["ssn_last4"]


def test_mismatched_mrn_and_ssn_is_not_exact_match():
    a = _identity(mrn="abc-123", ssn="999-12-3456")
    b = _identity(mrn="xyz-789", ssn="999-99-9999")
    result = match_deterministic(a, b)
    assert not result.is_exact_match
    assert result.matched_on == []


def test_no_strong_identifiers_present_is_not_exact_match():
    a = _identity()
    b = _identity()
    result = match_deterministic(a, b)
    assert not result.is_exact_match


def test_both_mrn_and_ssn_matching_reports_both():
    a = _identity(mrn="abc-123", ssn="999-12-3456")
    b = _identity(mrn="abc-123", ssn="999-12-3456")
    result = match_deterministic(a, b)
    assert result.matched_on == ["mrn", "ssn_full"]
