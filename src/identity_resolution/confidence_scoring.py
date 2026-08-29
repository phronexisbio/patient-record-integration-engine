"""Assigns an explicit confidence tier to every identity match attempt --
per docs/BUILD_PLAN.md Section 0, this is the project's core
differentiator: a match is never silently applied. Every pair of records
compared gets a tier, including "no match", so the absence of a match is
as auditable as its presence.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

from identity_resolution.deterministic_match import DeterministicMatchResult
from identity_resolution.probabilistic_match import ProbabilisticMatchResult

# Composite-score cutoffs for probabilistic_match.py's weighted score.
# A single source of truth referenced by identity_resolution and its
# tests -- never hardcode these thresholds elsewhere.
HIGH_CONFIDENCE_THRESHOLD = 0.85
LOW_CONFIDENCE_THRESHOLD = 0.60


class ConfidenceTier(str, Enum):
    EXACT = "exact"
    HIGH_CONFIDENCE_PROBABILISTIC = "high_confidence_probabilistic"
    LOW_CONFIDENCE_PROBABILISTIC = "low_confidence_probabilistic"
    NO_MATCH = "no_match"


@dataclass
class MatchDecision:
    tier: ConfidenceTier
    score: float
    method: str  # "deterministic" | "probabilistic"
    matched_fields: list[str] = field(default_factory=list)


def score_match(
    deterministic_result: DeterministicMatchResult,
    probabilistic_result: ProbabilisticMatchResult,
) -> MatchDecision:
    if deterministic_result.is_exact_match:
        return MatchDecision(
            tier=ConfidenceTier.EXACT,
            score=1.0,
            method="deterministic",
            matched_fields=deterministic_result.matched_on,
        )

    score = probabilistic_result.composite_score
    if score >= HIGH_CONFIDENCE_THRESHOLD:
        tier = ConfidenceTier.HIGH_CONFIDENCE_PROBABILISTIC
    elif score >= LOW_CONFIDENCE_THRESHOLD:
        tier = ConfidenceTier.LOW_CONFIDENCE_PROBABILISTIC
    else:
        tier = ConfidenceTier.NO_MATCH

    return MatchDecision(
        tier=tier,
        score=score,
        method="probabilistic",
        matched_fields=probabilistic_result.fields_compared,
    )
