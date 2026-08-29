"""Phase 4: provenance -- every resource written into the FHIR store
retains a source_file_ref pointing back to its original source system
and message/document ID (docs/BUILD_PLAN.md Phase 4), via two
complementary mechanisms:

1. A business `identifier` tag (SOURCE_FILE_REF_IDENTIFIER_SYSTEM) on the
   resource itself -- this doubles as the idempotency key: writing uses
   FHIR's standard conditional-update REST semantics
   (`PUT [base]/[type]?identifier=system|value`), so re-running the
   pipeline against an already-populated server upserts in place instead
   of duplicating (Section 0b).
2. A proper FHIR `Provenance` resource per written resource, recording
   which source system produced it and the original message/document ID
   -- queryable on its own, not just an inline tag.
"""

from __future__ import annotations

from datetime import datetime, timezone

import requests
from fhir.resources.R4B.identifier import Identifier
from fhir.resources.R4B.provenance import Provenance, ProvenanceAgent, ProvenanceEntity
from fhir.resources.R4B.reference import Reference

from common.models import SourceRef

SOURCE_FILE_REF_IDENTIFIER_SYSTEM = "urn:patient-record-integration-engine:source-file-ref"


def tag_with_identifier(resource, system: str, value: str):
    """Appends a business identifier to a resource that supports
    `.identifier` (Patient, Condition, Observation, MedicationRequest,
    Encounter all do). Idempotent: calling it again with the same
    (system, value) does not duplicate the identifier.

    HAPI's conditional-update REST semantics require the identifier used
    in `PUT [base]/[type]?identifier=system|value` to actually be
    present on the resource body being written -- so this must be
    called with the *same* system/value before
    HAPIFHIRWriter.upsert_by_identifier, or HAPI rejects the write with
    "did not satisfy the conditional URL"."""
    existing = resource.identifier or []
    already_tagged = any(i.system == system and i.value == value for i in existing)
    if not already_tagged:
        resource.identifier = existing + [Identifier(system=system, value=value)]
    return resource


def tag_with_source_identifier(resource, source: SourceRef):
    """Convenience wrapper: tags with the resource's own source_file_ref."""
    return tag_with_identifier(resource, SOURCE_FILE_REF_IDENTIFIER_SYSTEM, source.source_file_ref)


def build_provenance(resource_type: str, resource_id: str, source: SourceRef) -> Provenance:
    entity_what = Reference(
        identifier=Identifier(system=SOURCE_FILE_REF_IDENTIFIER_SYSTEM, value=source.source_file_ref),
        display=f"{source.source_type}:{source.message_or_document_id or source.source_file_ref}",
    )
    return Provenance(
        target=[Reference(reference=f"{resource_type}/{resource_id}")],
        recorded=datetime.now(timezone.utc).isoformat(),
        agent=[ProvenanceAgent(who=Reference(display=source.source_type))],
        entity=[ProvenanceEntity(role="source", what=entity_what)],
    )


class HAPIFHIRWriter:
    """Writes resources into a HAPI FHIR server via standard REST
    create/conditional-update operations -- no bespoke relational
    schema, per docs/BUILD_PLAN.md Phase 4."""

    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip("/")

    def upsert_by_identifier(self, resource, identifier_system: str, identifier_value: str) -> str:
        """Conditionally creates-or-updates `resource` via FHIR's
        standard conditional-update REST semantics
        (`PUT [base]/[type]?identifier=system|value`). Returns the
        server-assigned id -- stable across repeated calls with the same
        (identifier_system, identifier_value), which is what makes
        re-running the pipeline an upsert rather than a duplicate
        (Section 0b). Tags `resource` with that identifier first --
        HAPI rejects a conditional update whose body doesn't actually
        carry the identifier used to locate it."""
        tag_with_identifier(resource, identifier_system, identifier_value)
        resource_type = resource.get_resource_type()

        # Built via requests' `params=` so identifier_value's reserved
        # characters (a source_file_ref is a filesystem path or URL, and
        # can contain '#', '/', etc.) are correctly percent-encoded --
        # hand-interpolating them into an f-string URL previously let a
        # literal '#' get parsed as a URL fragment, silently truncating
        # the query.
        response = requests.put(
            f"{self.base_url}/{resource_type}",
            params={"identifier": f"{identifier_system}|{identifier_value}"},
            data=resource.model_dump_json(exclude_none=True),
            headers={"Content-Type": "application/fhir+json"},
            timeout=30,
        )
        response.raise_for_status()
        return response.json()["id"]

    def upsert_by_source_identifier(self, resource, source: SourceRef) -> str:
        """Convenience wrapper: upserts keyed on the resource's
        source_file_ref (already tagged via tag_with_source_identifier)."""
        return self.upsert_by_identifier(resource, SOURCE_FILE_REF_IDENTIFIER_SYSTEM, source.source_file_ref)

    def create(self, resource) -> str:
        """Plain create, for resources with no natural upsert key of
        their own (e.g. Provenance, which is keyed by its target)."""
        response = requests.post(
            f"{self.base_url}/{resource.get_resource_type()}",
            data=resource.model_dump_json(exclude_none=True),
            headers={"Content-Type": "application/fhir+json"},
            timeout=30,
        )
        response.raise_for_status()
        return response.json()["id"]

    def write_with_provenance(self, resource, source: SourceRef) -> tuple[str, str]:
        """Upserts `resource` by its source_file_ref identifier, then
        writes a fresh Provenance resource pointing at it. Provenance
        itself is not upserted (each write is its own record of "this
        happened"), but that's safe because the resource it targets is
        idempotent -- re-running the pipeline produces one clinical
        resource with N provenance records saying "this run confirmed
        it again", rather than N duplicate clinical resources.
        """
        resource_id = self.upsert_by_source_identifier(resource, source)
        provenance = build_provenance(resource.get_resource_type(), resource_id, source)
        provenance_id = self.create(provenance)
        return resource_id, provenance_id
