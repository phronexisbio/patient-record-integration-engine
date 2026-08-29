"""The structured harmonization decision log -- per docs/BUILD_PLAN.md
Phase 3e, every transform from structural_mapper.py, terminology_mapper.py,
unit_mapper.py, and conflict_resolver.py writes one entry here (source,
field, original value, harmonized value, rule applied, confidence). This
is a first-class deliverable (docs/harmonization_decisions.md), not a
debug log -- it must be generated, sorted deterministically, and
readable by a non-engineer reviewer.
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass(frozen=True)
class HarmonizationLogEntry:
    stage: str  # "structural" | "terminology" | "unit" | "conflict"
    source_type: str
    source_file_ref: str
    resource_type: str  # "Patient" | "Condition" | "Observation" | "MedicationRequest" | "Encounter"
    field: str
    original_value: str
    harmonized_value: str
    rule_applied: str
    confidence: float  # 1.0 = certain (lookup-table hit), 0.0 = unmapped/flagged for review


class HarmonizationLog:
    """An append-only collector. Entries are never mutated once added --
    a correction is a new entry, not an edit -- so the log itself is an
    audit trail."""

    def __init__(self) -> None:
        self._entries: list[HarmonizationLogEntry] = []

    def add(self, entry: HarmonizationLogEntry) -> None:
        self._entries.append(entry)

    def extend(self, entries: list[HarmonizationLogEntry]) -> None:
        self._entries.extend(entries)

    @property
    def entries(self) -> list[HarmonizationLogEntry]:
        """Sorted deterministically (Section 0b) -- never dict/list
        insertion order, which can vary across runs depending on
        traversal order upstream."""
        return sorted(
            self._entries,
            key=lambda e: (e.source_type, e.source_file_ref, e.resource_type, e.field, e.stage),
        )

    def __len__(self) -> int:
        return len(self._entries)

    def by_stage(self, stage: str) -> list[HarmonizationLogEntry]:
        return [e for e in self.entries if e.stage == stage]

    def unmapped_or_flagged(self) -> list[HarmonizationLogEntry]:
        return [e for e in self.entries if e.confidence == 0.0]


STAGE_TITLES = {
    "structural": "Structural Harmonization",
    "terminology": "Terminology Harmonization",
    "unit": "Unit & Value Harmonization",
    "conflict": "Conflict & Duplicate Resolution",
    # Not one of Phase 3's four harmonization sub-stages -- Phase 4's
    # patient-identity merge (src/assembly/longitudinal_builder.py)
    # reuses this same log/report machinery rather than inventing a
    # parallel one, since it's the same "log every decision with a
    # source and a rule" discipline Section 0 requires project-wide.
    "assembly": "Longitudinal Assembly (Patient Merge)",
}

STAGE_ORDER = ("structural", "terminology", "unit", "conflict", "assembly")


def render_markdown(log: HarmonizationLog, generated_at: datetime | None = None) -> str:
    generated_at = generated_at or datetime.now(timezone.utc)
    lines = [
        "# Harmonization Decisions",
        "",
        f"Generated {generated_at.isoformat()} by src/harmonization/harmonization_log.py "
        "from the committed fixture set -- not hand-written. Every row here is one "
        "logged transform: what the source said, what it was harmonized to, and the "
        "rule that decided it. Nothing in this pipeline changes a value silently.",
        "",
        f"**Total decisions logged: {len(log)}**",
        f"**Flagged for manual review (confidence 0.0): {len(log.unmapped_or_flagged())}**",
        "",
        "## Summary",
        "",
        "Most of the volume below is routine (a lab value's code gets tagged with "
        "its vocabulary, a date gets reformatted) -- this table is the fast way to "
        "see *what kinds* of decisions were made before reading individual rows.",
        "",
        "| Stage | Rule applied | Count |",
        "|---|---|---|",
    ]
    rule_counts: dict[tuple[str, str], int] = {}
    for entry in log.entries:
        key = (entry.stage, entry.rule_applied)
        rule_counts[key] = rule_counts.get(key, 0) + 1
    for (stage, rule), count in sorted(rule_counts.items(), key=lambda item: (item[0][0], -item[1])):
        lines.append(f"| {STAGE_TITLES.get(stage, stage)} | {rule} | {count} |")
    lines.append("")

    for stage in STAGE_ORDER:
        stage_entries = log.by_stage(stage)
        if not stage_entries:
            continue
        lines.append(f"## {STAGE_TITLES[stage]}")
        lines.append("")
        lines.append("| Source | Resource | Field | Original | Harmonized | Rule | Confidence |")
        lines.append("|---|---|---|---|---|---|---|")
        for entry in stage_entries:
            lines.append(
                f"| {entry.source_type} ({entry.source_file_ref}) | {entry.resource_type} | {entry.field} "
                f"| {entry.original_value} | {entry.harmonized_value} | {entry.rule_applied} | {entry.confidence} |"
            )
        lines.append("")

    flagged = log.unmapped_or_flagged()
    if flagged:
        lines.append("## Flagged for Manual Review")
        lines.append("")
        lines.append(
            "The following decisions could not be resolved with confidence and were "
            "logged rather than guessed. A human reviewer should confirm each one."
        )
        lines.append("")
        for entry in flagged:
            lines.append(
                f"- **{entry.resource_type}.{entry.field}** ({entry.source_type}, {entry.source_file_ref}): "
                f"`{entry.original_value}` -> `{entry.harmonized_value}` ({entry.rule_applied})"
            )
        lines.append("")

    return "\n".join(lines)


def write_harmonization_decisions(log: HarmonizationLog, path: str, generated_at: datetime | None = None) -> None:
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(render_markdown(log, generated_at=generated_at))
