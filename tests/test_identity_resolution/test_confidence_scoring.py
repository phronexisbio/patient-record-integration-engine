"""Phase 2: confidence_scoring.py -- every match gets an explicit tier,
never silently assumed. Tests the tiering boundaries directly against
fabricated inputs so they're independent of the string-similarity
algorithm's exact behavior (that's probabilistic_match.py's concern)."""

from identity_resolution.confidence_scoring import (
    HIGH_CONFIDENCE_THRESHOLD,
    LOW_CONFIDENCE_THRESHOLD,
    ConfidenceTier,
    score_match,
)
from identity_resolution.deterministic_match import DeterministicMatchResult
from identity_resolution.probabilistic_match import ProbabilisticMatchResult


def _det(is_exact=False, matched_on=None):
    return DeterministicMatchResult(is_exact_match=is_exact, matched_on=matched_on or [])


def _prob(score, fields=None):
    return ProbabilisticMatchResult(composite_score=score, fields_compared=fields or [])


def test_deterministic_exact_match_wins_regardless_of_probabilistic_score():
    decision = score_match(_det(is_exact=True, matched_on=["mrn"]), _prob(0.0))
    assert decision.tier == ConfidenceTier.EXACT
    assert decision.score == 1.0
    assert decision.method == "deterministic"
    assert decision.matched_fields == ["mrn"]


def test_score_at_high_threshold_is_high_confidence():
    decision = score_match(_det(), _prob(HIGH_CONFIDENCE_THRESHOLD))
    assert decision.tier == ConfidenceTier.HIGH_CONFIDENCE_PROBABILISTIC


def test_score_just_below_high_threshold_is_low_confidence():
    decision = score_match(_det(), _prob(HIGH_CONFIDENCE_THRESHOLD - 0.001))
    assert decision.tier == ConfidenceTier.LOW_CONFIDENCE_PROBABILISTIC


def test_score_at_low_threshold_is_low_confidence():
    decision = score_match(_det(), _prob(LOW_CONFIDENCE_THRESHOLD))
    assert decision.tier == ConfidenceTier.LOW_CONFIDENCE_PROBABILISTIC


def test_score_just_below_low_threshold_is_no_match():
    decision = score_match(_det(), _prob(LOW_CONFIDENCE_THRESHOLD - 0.001))
    assert decision.tier == ConfidenceTier.NO_MATCH


def test_no_match_is_still_an_explicit_decision_not_a_dropped_pair():
    decision = score_match(_det(), _prob(0.0))
    assert decision.tier == ConfidenceTier.NO_MATCH
    assert decision.method == "probabilistic"
    assert isinstance(decision.score, float)
