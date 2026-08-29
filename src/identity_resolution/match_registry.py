"""Persists identity matches to Postgres with source references,
confidence, and timestamp -- per docs/BUILD_PLAN.md Phase 2 and Section 0
("every identity match must be logged with a confidence score and a
source reference -- never silently applied").

Also the orchestration entrypoint (resolve_and_persist_matches) that ties
deterministic_match, probabilistic_match, and confidence_scoring together
over a set of ingested identities and writes the outcome -- including
"no match" outcomes, which are as auditable as matches.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from itertools import combinations

from sqlalchemy import Column, DateTime, Float, Integer, String, create_engine
from sqlalchemy.orm import Session, declarative_base

from common.config import postgres_dsn
from common.models import PatientIdentity
from identity_resolution.confidence_scoring import MatchDecision, score_match
from identity_resolution.deterministic_match import match_deterministic
from identity_resolution.probabilistic_match import match_probabilistic

Base = declarative_base()


class PatientMatch(Base):
    __tablename__ = "patient_matches"

    id = Column(Integer, primary_key=True, autoincrement=True)
    source_a_type = Column(String, nullable=False)
    source_a_ref = Column(String, nullable=False)
    source_b_type = Column(String, nullable=False)
    source_b_ref = Column(String, nullable=False)
    confidence_tier = Column(String, nullable=False)
    confidence_score = Column(Float, nullable=False)
    match_method = Column(String, nullable=False)
    matched_fields = Column(String, nullable=False)  # comma-joined, sorted
    created_at = Column(DateTime(timezone=True), nullable=False)


def get_engine(dsn: str | None = None):
    return create_engine(dsn or postgres_dsn())


def init_schema(engine) -> None:
    Base.metadata.create_all(engine)


@dataclass
class ResolvedMatch:
    identity_a: PatientIdentity
    identity_b: PatientIdentity
    decision: MatchDecision


def _identity_sort_key(identity: PatientIdentity) -> tuple[str, str]:
    return (identity.source.source_type, identity.source.source_file_ref)


def resolve_matches(identities: list[PatientIdentity]) -> list[ResolvedMatch]:
    """Pairwise-compares every identity against every other (deterministic
    then probabilistic fallback) and returns a decision for every pair,
    including NO_MATCH -- the absence of a match is logged, not dropped.

    Identities are sorted before pairing (Section 0b: deterministic
    ordering) so re-running against the same input always produces
    pairs, and therefore registry rows, in the same order.
    """
    sorted_identities = sorted(identities, key=_identity_sort_key)

    results = []
    for identity_a, identity_b in combinations(sorted_identities, 2):
        deterministic_result = match_deterministic(identity_a, identity_b)
        probabilistic_result = match_probabilistic(identity_a, identity_b)
        decision = score_match(deterministic_result, probabilistic_result)
        results.append(ResolvedMatch(identity_a=identity_a, identity_b=identity_b, decision=decision))

    return results


def persist_matches(engine, resolved_matches: list[ResolvedMatch], recorded_at: datetime | None = None) -> None:
    recorded_at = recorded_at or datetime.now(timezone.utc)

    # Sorted defensively even though resolve_matches() already produces a
    # deterministic order, so a caller that assembled its own list of
    # ResolvedMatch out of order still writes rows in a stable sequence
    # (Section 0b: deterministic ordering "everywhere it matters").
    ordered = sorted(
        resolved_matches,
        key=lambda r: (
            r.identity_a.source.source_type,
            r.identity_a.source.source_file_ref,
            r.identity_b.source.source_type,
            r.identity_b.source.source_file_ref,
        ),
    )

    with Session(engine) as session:
        for resolved in ordered:
            session.add(
                PatientMatch(
                    source_a_type=resolved.identity_a.source.source_type,
                    source_a_ref=resolved.identity_a.source.source_file_ref,
                    source_b_type=resolved.identity_b.source.source_type,
                    source_b_ref=resolved.identity_b.source.source_file_ref,
                    confidence_tier=resolved.decision.tier.value,
                    confidence_score=resolved.decision.score,
                    match_method=resolved.decision.method,
                    matched_fields=",".join(sorted(resolved.decision.matched_fields)),
                    created_at=recorded_at,
                )
            )
        session.commit()


def resolve_and_persist_matches(engine, identities: list[PatientIdentity]) -> list[ResolvedMatch]:
    resolved_matches = resolve_matches(identities)
    persist_matches(engine, resolved_matches)
    return resolved_matches
