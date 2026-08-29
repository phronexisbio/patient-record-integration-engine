"""Phase 2: probabilistic_match.py -- deterministic, fixed-weight
name+DOB+address scoring (no run-to-run variance, per Section 0b)."""

from common.models import PatientIdentity, SourceRef
from identity_resolution.probabilistic_match import match_probabilistic


def _identity(family, given, dob, address_line=""):
    return PatientIdentity(
        source=SourceRef(source_type="test", source_file_ref="x"),
        mrn=None,
        ssn=None,
        family_name=family,
        given_names=[given],
        gender_raw="",
        birth_date_raw=dob,
        address_line=address_line,
    )


def test_identical_records_score_near_one():
    a = _identity("Smith", "John", "1980-01-01", "123 Main St")
    b = _identity("Smith", "John", "1980-01-01", "123 Main St")
    result = match_probabilistic(a, b)
    assert result.composite_score == 1.0
    assert result.fields_compared == ["address", "birth_date", "family_name", "given_name"]


def test_completely_different_records_score_low():
    a = _identity("Smith", "John", "1980-01-01", "123 Main St")
    b = _identity("Nakamura", "Yuki", "1955-06-15", "999 Far Away Blvd")
    result = match_probabilistic(a, b)
    assert result.composite_score < 0.5


def test_missing_field_on_either_side_is_excluded_not_treated_as_match():
    a = _identity("Smith", "John", "1980-01-01", address_line="")
    b = _identity("Smith", "John", "1980-01-01", address_line="")
    result = match_probabilistic(a, b)
    assert "address" not in result.fields_compared
    # score should be computed only over name+dob, not inflated by a
    # spurious empty-string-vs-empty-string address "match"
    assert result.composite_score == 1.0


def test_score_is_deterministic_across_repeated_calls():
    a = _identity("Johnson", "Mary", "1990-03-22", "456 Oak Ave")
    b = _identity("Jonson", "Mary", "1990-03-22", "456 Oak Ave")
    scores = {match_probabilistic(a, b).composite_score for _ in range(5)}
    assert len(scores) == 1


def test_dob_mismatch_heavily_penalizes_even_with_perfect_name_and_address():
    """DOB carries the heaviest weight deliberately -- two different
    people are far more likely to share a name+address than a birth
    date."""
    a = _identity("Smith", "John", "1980-01-01", "123 Main St")
    b = _identity("Smith", "John", "1955-06-15", "123 Main St")
    result = match_probabilistic(a, b)
    assert result.field_scores["birth_date"] == 0.0
    assert result.composite_score < 0.60
