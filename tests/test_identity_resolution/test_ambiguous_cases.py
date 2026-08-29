"""Phase 2 (plan-required): deliberately ambiguous identity cases --
same name/different DOB, and same DOB/misspelled name -- must be flagged
by the resolver's explicit confidence tier rather than silently guessed
one way or the other. See docs/BUILD_PLAN.md Phase 2's test bullet.
"""

from common.models import PatientIdentity, SourceRef
from identity_resolution.confidence_scoring import ConfidenceTier, score_match
from identity_resolution.deterministic_match import match_deterministic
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


def _resolve(a, b):
    return score_match(match_deterministic(a, b), match_probabilistic(a, b))


def test_same_name_different_dob_is_not_confidently_matched():
    """Same name, same address, different DOB -- plausibly two different
    people at the same address (e.g. parent/child) with no strong
    identifier in common. Must never be EXACT or HIGH_CONFIDENCE."""
    a = _identity("Smith", "John", "1980-01-01", "123 Main St")
    b = _identity("Smith", "John", "1955-06-15", "123 Main St")

    decision = _resolve(a, b)

    assert decision.tier not in (ConfidenceTier.EXACT, ConfidenceTier.HIGH_CONFIDENCE_PROBABILISTIC)
    assert decision.method == "probabilistic"


def test_same_dob_misspelled_name_is_flagged_as_probable_match():
    """Same DOB, minor family-name misspelling, same address -- a
    realistic single-character data-entry discrepancy. Must be
    recognized as a probable match (not NO_MATCH), but explicitly via
    the probabilistic path -- never silently promoted to EXACT, since no
    strong identifier actually agrees."""
    a = _identity("Johnson", "Mary", "1990-03-22", "456 Oak Ave")
    b = _identity("Jonson", "Mary", "1990-03-22", "456 Oak Ave")

    decision = _resolve(a, b)

    assert decision.tier in (
        ConfidenceTier.HIGH_CONFIDENCE_PROBABILISTIC,
        ConfidenceTier.LOW_CONFIDENCE_PROBABILISTIC,
    )
    assert decision.method == "probabilistic"
    assert decision.score < 1.0  # never conflated with a deterministic exact match
