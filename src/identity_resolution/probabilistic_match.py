"""Probabilistic identity matching (name + DOB + address) for record pairs
that lack a shared strong identifier, using recordlinkage's Jaro-Winkler
string comparison and exact-date comparison.

Per docs/BUILD_PLAN.md Section 0b, this must be deterministic -- no
run-to-run variance in match scores. Jaro-Winkler and exact-match
comparisons are themselves deterministic algorithms (no RNG involved), so
no explicit seed is needed here; this differs from, say, a k-means or EM
classifier, which recordlinkage also offers but which this module
deliberately avoids in favor of a transparent, auditable fixed-weight
score -- appropriate given the project's core requirement that every
match be logged with a confidence score a human can trace, not a
black-box classification.
"""

from __future__ import annotations

from dataclasses import dataclass, field

import pandas as pd
import recordlinkage

from common.models import PatientIdentity

# Weight given to each field's similarity when computing the composite
# score, only over fields where both records have a non-empty value
# (weights are renormalized over the fields actually compared -- an
# empty-vs-empty field is never treated as a match). DOB carries the
# heaviest weight deliberately: two different people are far more likely
# to share a surname or a street than a birth date, so a DOB mismatch
# should suppress the score even when the name looks similar (the "same
# name, different DOB" ambiguous case Phase 2's tests require).
FIELD_WEIGHTS = {
    "family_name": 0.25,
    "given_name": 0.15,
    "birth_date": 0.45,
    "address": 0.15,
}


@dataclass
class ProbabilisticMatchResult:
    composite_score: float
    field_scores: dict[str, float] = field(default_factory=dict)
    fields_compared: list[str] = field(default_factory=list)


def _address_string(identity: PatientIdentity) -> str:
    return " ".join(
        part for part in (identity.address_line, identity.city, identity.state, identity.postal_code) if part
    ).strip()


def match_probabilistic(a: PatientIdentity, b: PatientIdentity) -> ProbabilisticMatchResult:
    df_a = pd.DataFrame(
        [
            {
                "family_name": a.family_name or "",
                "given_name": (a.given_names[0] if a.given_names else ""),
                "birth_date": a.birth_date_raw or "",
                "address": _address_string(a),
            }
        ],
        index=["a"],
    )
    df_b = pd.DataFrame(
        [
            {
                "family_name": b.family_name or "",
                "given_name": (b.given_names[0] if b.given_names else ""),
                "birth_date": b.birth_date_raw or "",
                "address": _address_string(b),
            }
        ],
        index=["b"],
    )

    compare = recordlinkage.Compare()
    compare.string("family_name", "family_name", method="jarowinkler", label="family_name")
    compare.string("given_name", "given_name", method="jarowinkler", label="given_name")
    compare.exact("birth_date", "birth_date", label="birth_date")
    compare.string("address", "address", method="jarowinkler", label="address")

    pairs = pd.MultiIndex.from_tuples([("a", "b")])
    raw_scores = compare.compute(pairs, df_a, df_b).iloc[0].to_dict()

    field_scores: dict[str, float] = {}
    for field_name in FIELD_WEIGHTS:
        value_a = df_a.iloc[0][field_name]
        value_b = df_b.iloc[0][field_name]
        if not value_a or not value_b:
            continue  # excluded, not treated as a match -- see FIELD_WEIGHTS docstring
        field_scores[field_name] = float(raw_scores[field_name])

    if not field_scores:
        return ProbabilisticMatchResult(composite_score=0.0, field_scores={}, fields_compared=[])

    total_weight = sum(FIELD_WEIGHTS[f] for f in field_scores)
    composite_score = sum(FIELD_WEIGHTS[f] * score for f, score in field_scores.items()) / total_weight

    return ProbabilisticMatchResult(
        composite_score=composite_score,
        field_scores=field_scores,
        fields_compared=sorted(field_scores),
    )
