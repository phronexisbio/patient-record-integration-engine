"""Exact identity matching on strong identifiers: MRN, and SSN (full or
last-4, since one source may only carry a truncated SSN).

Per docs/BUILD_PLAN.md Phase 2, a deterministic match is never inferred
from anything but an exact identifier match -- name/DOB/address
similarity, however high, is probabilistic_match.py's job, not this
module's.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from common.models import PatientIdentity


@dataclass
class DeterministicMatchResult:
    is_exact_match: bool
    matched_on: list[str] = field(default_factory=list)


def _ssn_last4(ssn: str) -> str:
    digits = "".join(c for c in ssn if c.isdigit())
    return digits[-4:] if len(digits) >= 4 else digits


def match_deterministic(a: PatientIdentity, b: PatientIdentity) -> DeterministicMatchResult:
    matched_on: list[str] = []

    if a.mrn and b.mrn and a.mrn == b.mrn:
        matched_on.append("mrn")

    if a.ssn and b.ssn:
        if a.ssn == b.ssn:
            matched_on.append("ssn_full")
        elif _ssn_last4(a.ssn) == _ssn_last4(b.ssn):
            matched_on.append("ssn_last4")

    return DeterministicMatchResult(is_exact_match=bool(matched_on), matched_on=sorted(matched_on))
