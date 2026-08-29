"""Phase 3d: conflict & duplicate resolution -- when the same fact (e.g.
"is this patient currently on lisinopril") appears from two sources with
different values, apply an explicit resolution rule and log it. Never a
silent overwrite, and never silent even when there is no conflict --
sources that agree are logged too, so "no conflict" is a stated
conclusion, not an absence of information.

Rule: most-recent-source-wins, using each candidate's own timestamp
(already normalized to ISO 8601 by unit_mapper.py, so string comparison
sorts chronologically). If a genuine conflict exists but no reliable
timestamp lets us pick a winner, it is flagged for manual review rather
than guessed -- see docs/BUILD_PLAN.md Phase 3d.
"""

from __future__ import annotations

from dataclasses import dataclass

from fhir.resources.R4B.medicationrequest import MedicationRequest

from common.models import SourceRef
from harmonization.harmonization_log import HarmonizationLogEntry


@dataclass
class MedicationCandidate:
    resource: MedicationRequest
    source: SourceRef
    authored_on_iso: str  # "" if unavailable


@dataclass
class ConflictResolution:
    code: str
    winning_candidate: MedicationCandidate | None
    all_candidates: list[MedicationCandidate]
    rule_applied: str
    confidence: float
    had_conflict: bool


def _candidate_sort_key(candidate: MedicationCandidate) -> tuple[str, str]:
    return (candidate.source.source_type, candidate.source.source_file_ref)


def resolve_medication_conflict(code: str, candidates: list[MedicationCandidate]) -> tuple[ConflictResolution, list[HarmonizationLogEntry]]:
    ordered = sorted(candidates, key=_candidate_sort_key)
    statuses = {c.resource.status for c in ordered}

    log: list[HarmonizationLogEntry] = []

    if len(ordered) == 1:
        resolution = ConflictResolution(
            code=code,
            winning_candidate=ordered[0],
            all_candidates=ordered,
            rule_applied="single_source_no_conflict",
            confidence=1.0,
            had_conflict=False,
        )
        log.append(_log_entry(resolution, ordered[0]))
        return resolution, log

    if len(statuses) == 1:
        resolution = ConflictResolution(
            code=code,
            winning_candidate=ordered[0],
            all_candidates=ordered,
            rule_applied="consistent_across_sources",
            confidence=1.0,
            had_conflict=False,
        )
        log.append(_log_entry(resolution, ordered[0]))
        return resolution, log

    dated = sorted(
        (c for c in ordered if c.authored_on_iso),
        key=lambda c: (c.authored_on_iso, _candidate_sort_key(c)),
    )
    if not dated:
        resolution = ConflictResolution(
            code=code,
            winning_candidate=None,
            all_candidates=ordered,
            rule_applied="flagged_for_manual_review:no_timestamp_to_break_tie",
            confidence=0.0,
            had_conflict=True,
        )
        log.append(_log_entry(resolution, None))
        return resolution, log

    winner = dated[-1]  # most recent
    resolution = ConflictResolution(
        code=code,
        winning_candidate=winner,
        all_candidates=ordered,
        rule_applied="most_recent_source_wins",
        confidence=1.0,
        had_conflict=True,
    )
    log.append(_log_entry(resolution, winner))
    for candidate in ordered:
        if candidate is not winner:
            log.append(
                HarmonizationLogEntry(
                    stage="conflict",
                    source_type=candidate.source.source_type,
                    source_file_ref=candidate.source.source_file_ref,
                    resource_type="MedicationRequest",
                    field="status",
                    original_value=f"{candidate.resource.status} (authored {candidate.authored_on_iso or 'unknown'})",
                    harmonized_value=f"superseded_by:{winner.source.source_type}:{winner.source.source_file_ref}",
                    rule_applied="most_recent_source_wins",
                    confidence=1.0,
                )
            )
    return resolution, log


def _log_entry(resolution: ConflictResolution, chosen: MedicationCandidate | None) -> HarmonizationLogEntry:
    if chosen is None:
        return HarmonizationLogEntry(
            stage="conflict",
            source_type="multiple",
            source_file_ref=",".join(sorted(c.source.source_file_ref for c in resolution.all_candidates)),
            resource_type="MedicationRequest",
            field="status",
            original_value=",".join(sorted({c.resource.status for c in resolution.all_candidates})),
            harmonized_value="(unresolved -- manual review required)",
            rule_applied=resolution.rule_applied,
            confidence=0.0,
        )
    values = ",".join(sorted({c.resource.status for c in resolution.all_candidates}))
    return HarmonizationLogEntry(
        stage="conflict",
        source_type=chosen.source.source_type,
        source_file_ref=chosen.source.source_file_ref,
        resource_type="MedicationRequest",
        field="status",
        original_value=values,
        harmonized_value=chosen.resource.status,
        rule_applied=resolution.rule_applied,
        confidence=resolution.confidence,
    )


def resolve_medication_conflicts_for_patient(
    candidates_by_code: dict[str, list[MedicationCandidate]]
) -> tuple[list[ConflictResolution], list[HarmonizationLogEntry]]:
    resolutions: list[ConflictResolution] = []
    log: list[HarmonizationLogEntry] = []
    for code in sorted(candidates_by_code):
        resolution, entries = resolve_medication_conflict(code, candidates_by_code[code])
        resolutions.append(resolution)
        log.extend(entries)
    return resolutions, log
