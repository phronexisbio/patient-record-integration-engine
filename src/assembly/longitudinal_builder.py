"""Phase 4: longitudinal assembly -- given identity_resolution's match
decisions and harmonization's FHIR-shaped resources, groups records by
resolved real-world patient and merges each cluster's per-source Patient
identity into one canonical Patient, forming the one longitudinal
timeline docs/BUILD_PLAN.md Phase 4 asks for.

Clustering uses a plain union-find over identity_resolution's pairwise
match decisions (recordlinkage.ConnectedComponents does the same thing
but pulls in networkx as a dependency for something ~15 lines of
standard graph code covers) -- any pair with a non-NO_MATCH tier links
its two source records into the same patient, and matches are
transitive (A~B, B~C => A~B~C), matching how identity resolution
findings are actually meant to be used downstream.
"""

from __future__ import annotations

from common.models import PatientIdentity
from harmonization.harmonization_log import HarmonizationLogEntry
from identity_resolution.confidence_scoring import ConfidenceTier
from identity_resolution.match_registry import ResolvedMatch

# The canonical, assembled Patient for a resolved real-world identity is
# upserted by MRN, not by any single source's source_file_ref -- it
# doesn't belong to one source, it's the merge of all of them.
RESOLVED_PATIENT_IDENTIFIER_SYSTEM = "urn:patient-record-integration-engine:resolved-patient-mrn"

# Priority order used to pick which source's value wins when merging a
# field that more than one source populated -- FHIR-native data is
# generally the most complete/structured in this project's sources
# (SSN, full address, phone all present where CCDA/HL7v2 have
# deliberate gaps per docs/fixture_discrepancies.md), so it goes first;
# anything not listed falls back to alphabetical order.
SOURCE_PRIORITY = ["fhir", "ccda", "hl7v2"]


def _node_key(identity: PatientIdentity) -> str:
    return f"{identity.source.source_type}:{identity.source.source_file_ref}"


def _find(parent: dict[str, str], node: str) -> str:
    while parent[node] != node:
        parent[node] = parent[parent[node]]
        node = parent[node]
    return node


def _union(parent: dict[str, str], a: str, b: str) -> None:
    root_a, root_b = _find(parent, a), _find(parent, b)
    if root_a != root_b:
        # Deterministic tie-break: smaller key becomes the root, so the
        # resulting cluster ids don't depend on traversal order.
        if root_a < root_b:
            parent[root_b] = root_a
        else:
            parent[root_a] = root_b


def cluster_identities(resolved_matches: list[ResolvedMatch]) -> list[list[PatientIdentity]]:
    """Returns clusters (one per resolved real-world patient) of
    PatientIdentity, each cluster containing every source's identity
    record that resolved (directly or transitively) to the same person.
    Deterministically ordered: clusters sorted by their smallest member
    key, members within a cluster sorted the same way.
    """
    parent: dict[str, str] = {}
    nodes_by_key: dict[str, PatientIdentity] = {}

    for match in resolved_matches:
        for identity in (match.identity_a, match.identity_b):
            key = _node_key(identity)
            if key not in parent:
                parent[key] = key
                nodes_by_key[key] = identity

    for match in sorted(resolved_matches, key=lambda m: (_node_key(m.identity_a), _node_key(m.identity_b))):
        if match.decision.tier != ConfidenceTier.NO_MATCH:
            _union(parent, _node_key(match.identity_a), _node_key(match.identity_b))

    clusters: dict[str, list[str]] = {}
    for key in sorted(nodes_by_key):
        root = _find(parent, key)
        clusters.setdefault(root, []).append(key)

    return [
        [nodes_by_key[key] for key in sorted(member_keys)]
        for _, member_keys in sorted(clusters.items())
    ]


def _source_priority_rank(source_type: str) -> int:
    return SOURCE_PRIORITY.index(source_type) if source_type in SOURCE_PRIORITY else len(SOURCE_PRIORITY)


def merge_patient_identities(identities: list[PatientIdentity]) -> tuple[PatientIdentity, list[HarmonizationLogEntry]]:
    """Deterministically merges one cluster's per-source PatientIdentity
    records into a single canonical one: for each field, the
    highest-priority source (SOURCE_PRIORITY) that populated it wins.
    Every field's winning source is logged."""
    ordered = sorted(identities, key=lambda i: (_source_priority_rank(i.source.source_type), i.source.source_file_ref))
    primary_source = ordered[0].source

    log: list[HarmonizationLogEntry] = []

    def pick(field_name: str, getter):
        for identity in ordered:
            value = getter(identity)
            if value:
                if identity is not ordered[0]:
                    log.append(
                        HarmonizationLogEntry(
                            stage="assembly",
                            source_type=identity.source.source_type,
                            source_file_ref=identity.source.source_file_ref,
                            resource_type="Patient",
                            field=field_name,
                            original_value=str(value),
                            harmonized_value=str(value),
                            rule_applied=f"merge:filled_from_{identity.source.source_type}_(primary_source_had_no_value)",
                            confidence=1.0,
                        )
                    )
                return value
        return None

    mrn = pick("mrn", lambda i: i.mrn)
    ssn = pick("ssn", lambda i: i.ssn)
    family_name = pick("family_name", lambda i: i.family_name) or ""
    given_names = pick("given_names", lambda i: i.given_names) or []
    gender_raw = pick("gender_raw", lambda i: i.gender_raw) or ""
    birth_date_raw = pick("birth_date_raw", lambda i: i.birth_date_raw) or ""
    address_line = pick("address_line", lambda i: i.address_line) or ""
    city = pick("city", lambda i: i.city) or ""
    state = pick("state", lambda i: i.state) or ""
    postal_code = pick("postal_code", lambda i: i.postal_code) or ""
    phone = pick("phone", lambda i: i.phone) or ""

    merged = PatientIdentity(
        source=primary_source,
        mrn=mrn,
        ssn=ssn,
        family_name=family_name,
        given_names=given_names,
        gender_raw=gender_raw,
        birth_date_raw=birth_date_raw,
        address_line=address_line,
        city=city,
        state=state,
        postal_code=postal_code,
        phone=phone,
    )
    return merged, log
