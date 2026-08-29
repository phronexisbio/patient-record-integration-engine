"""Phase 5: Proof-of-Value Analysis -- medication reconciliation.

Queries the *assembled* HAPI FHIR store (src/pipeline.py's output) for
one resolved patient's MedicationRequest resources -- FHIR-native orders
(including the active one), CCDA's historical list, and an HL7v2
pharmacy-fill event -- and produces one deduplicated, chronologically
ordered medication list, reusing harmonization's own conflict-resolution
rule (most-recent-source-wins) to mark each drug's current status.

This module visibly depends on the earlier phases having succeeded:
querying the FHIR server for one resolved patient's resources only
returns a coherent, cross-source picture because identity resolution
(Phase 2) linked the three sources' records to the same canonical
Patient, and harmonization (Phase 3) normalized every drug code to RxNorm
before assembly (Phase 4) wrote it -- grouping by `code` here only
groups the same real drug because of that. Point this at an
unharmonized or unresolved data set and it would silently show three
disconnected, differently-coded medication lists instead of one.
"""

from __future__ import annotations

from dataclasses import dataclass

import requests
from fhir.resources.R4B.medicationrequest import MedicationRequest

from common.models import SourceRef
from harmonization.conflict_resolver import MedicationCandidate, resolve_medication_conflicts_for_patient

SOURCE_FILE_REF_IDENTIFIER_SYSTEM = "urn:patient-record-integration-engine:source-file-ref"


@dataclass
class MedicationEvent:
    code: str
    display: str
    status: str
    event_date: str  # ISO 8601, "" if unavailable
    source_type: str
    source_file_ref: str
    is_current: bool  # this source's record is the most recent evidence for this drug


def infer_source_type(source_file_ref: str, base_url: str) -> str:
    if "ccda_docs" in source_file_ref:
        return "ccda"
    if "hl7v2_feeds" in source_file_ref:
        return "hl7v2"
    if base_url in source_file_ref:
        return "fhir"
    return "unknown"


def _source_from_resource(resource: MedicationRequest, base_url: str) -> SourceRef:
    identifier = next(
        (i for i in (resource.identifier or []) if i.system == SOURCE_FILE_REF_IDENTIFIER_SYSTEM), None
    )
    source_file_ref = identifier.value if identifier else ""
    return SourceRef(source_type=infer_source_type(source_file_ref, base_url), source_file_ref=source_file_ref)


def fetch_medication_requests(base_url: str, patient_fhir_id: str) -> list[MedicationRequest]:
    response = requests.get(
        f"{base_url}/MedicationRequest", params={"patient": patient_fhir_id, "_count": "200"}, timeout=30
    )
    response.raise_for_status()
    return [MedicationRequest.model_validate(entry["resource"]) for entry in response.json().get("entry", [])]


def reconcile_medications(base_url: str, patient_fhir_id: str) -> list[MedicationEvent]:
    resources = fetch_medication_requests(base_url, patient_fhir_id)

    candidates_by_code: dict[str, list[MedicationCandidate]] = {}
    for resource in resources:
        coding = resource.medicationCodeableConcept.coding[0]
        source = _source_from_resource(resource, base_url)
        event_date = resource.authoredOn.isoformat() if resource.authoredOn else ""
        candidates_by_code.setdefault(coding.code, []).append(
            MedicationCandidate(resource=resource, source=source, authored_on_iso=event_date)
        )

    resolutions, _ = resolve_medication_conflicts_for_patient(candidates_by_code)
    current_source_refs = {
        resolution.winning_candidate.source.source_file_ref
        for resolution in resolutions
        if resolution.winning_candidate is not None
    }

    events = []
    for code, candidates in candidates_by_code.items():
        for candidate in candidates:
            coding = candidate.resource.medicationCodeableConcept.coding[0]
            events.append(
                MedicationEvent(
                    code=code,
                    display=coding.display or "",
                    status=candidate.resource.status,
                    event_date=candidate.authored_on_iso,
                    source_type=candidate.source.source_type,
                    source_file_ref=candidate.source.source_file_ref,
                    is_current=candidate.source.source_file_ref in current_source_refs,
                )
            )

    # Chronologically ordered; deterministic tie-break (Section 0b) when
    # dates are equal or missing.
    return sorted(events, key=lambda e: (e.event_date or "0000-00-00", e.code, e.source_file_ref))


def render_medication_list_markdown(patient_display: str, events: list[MedicationEvent]) -> str:
    lines = [f"### {patient_display}", ""]
    if not events:
        lines.append("_No medications found for this patient._")
        return "\n".join(lines)

    by_code: dict[str, list[MedicationEvent]] = {}
    for event in events:
        by_code.setdefault(event.code, []).append(event)

    for code in sorted(by_code):
        drug_events = by_code[code]
        current = next((e for e in drug_events if e.is_current), None)
        display = drug_events[0].display
        lines.append(f"**{display}** (RxNorm {code})")
        if current:
            lines.append(f"- Current status: **{current.status}** (as of {current.event_date or 'unknown date'}, per {current.source_type})")
        lines.append("")
        lines.append("| Date | Status | Source | Current? |")
        lines.append("|---|---|---|---|")
        for event in drug_events:
            marker = "✓" if event.is_current else ""
            lines.append(f"| {event.event_date or 'unknown'} | {event.status} | {event.source_type} | {marker} |")
        lines.append("")

    return "\n".join(lines)
