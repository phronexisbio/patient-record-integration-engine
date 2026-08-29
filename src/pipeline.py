#!/usr/bin/env python3
"""The end-to-end pipeline: ingest all three sources for the fixture
cohort, resolve identities across them, harmonize every clinical fact,
assemble one longitudinal record per resolved patient into the HAPI FHIR
server (idempotently), and write both generated deliverables --
docs/harmonization_decisions.md and run_manifest.json (Section 0b).

Run via ./scripts/bootstrap.sh, or directly: `uv run python src/pipeline.py`
(a plain script invocation, not `-m src.pipeline` -- this repo treats
src/ itself as the import root, matching pytest's `pythonpath = ["src"]`
config, so every internal import here is `from assembly...`/
`from harmonization...` etc., not `from src.assembly...`).
"""

from __future__ import annotations

import os
from collections import defaultdict

from fhir.resources.R4B.reference import Reference

from analysis.medication_reconciliation import reconcile_medications, render_medication_list_markdown
from assembly.longitudinal_builder import (
    RESOLVED_PATIENT_IDENTIFIER_SYSTEM,
    cluster_identities,
    merge_patient_identities,
)
from assembly.provenance import HAPIFHIRWriter
from common.config import CCDA_DOCS_DIR, DOCS_DIR, HL7V2_FEEDS_DIR
from common.run_manifest import write_run_manifest
from harmonization.conflict_resolver import MedicationCandidate, resolve_medication_conflicts_for_patient
from harmonization.harmonization_log import HarmonizationLog, HarmonizationLogEntry, write_harmonization_decisions
from harmonization.structural_mapper import (
    map_condition,
    map_encounter,
    map_medication,
    map_observation,
    map_patient_identity,
)
from harmonization.terminology_mapper import (
    map_condition_terminology,
    map_medication_terminology,
    map_observation_terminology,
)
from harmonization.unit_mapper import map_observation_unit, normalize_datetime
from identity_resolution.match_registry import get_engine, init_schema, persist_matches, resolve_matches
from ingestion.ccda_parser import parse_ccda_file
from ingestion.fhir_client import FHIRSourceClient, seed_fixture_patients
from ingestion.hl7v2_parser import parse_hl7v2_file


def _node_key(identity) -> str:
    return f"{identity.source.source_type}:{identity.source.source_file_ref}"


def ingest_all_sources(fhir_client: FHIRSourceClient) -> tuple[list, dict]:
    """Returns (all_identities, records_by_node_key) across every source
    for the fixture cohort -- FHIR (all clinical history), CCDA, and
    every HL7v2 message type present per patient (ADT always, ORU and
    RDS where the fixture set has them)."""
    patient_ids = seed_fixture_patients(fhir_client)

    identities = []
    records_by_node_key = {}

    def register(record) -> None:
        identities.append(record.identity)
        records_by_node_key[_node_key(record.identity)] = record

    for base_name, fhir_id in sorted(patient_ids.items()):
        register(fhir_client.fetch_patient_record(fhir_id))
        register(parse_ccda_file(os.path.join(CCDA_DOCS_DIR, f"{base_name}.xml")))
        register(parse_hl7v2_file(os.path.join(HL7V2_FEEDS_DIR, f"{base_name}_adt_a01.hl7")))

        oru_path = os.path.join(HL7V2_FEEDS_DIR, f"{base_name}_oru_r01.hl7")
        if os.path.isfile(oru_path):
            register(parse_hl7v2_file(oru_path))

        rds_path = os.path.join(HL7V2_FEEDS_DIR, f"{base_name}_rds_o13.hl7")
        if os.path.isfile(rds_path):
            register(parse_hl7v2_file(rds_path))

    return identities, records_by_node_key


def assemble_patient(
    cluster: list,
    records_by_node_key: dict,
    writer: HAPIFHIRWriter,
    log: HarmonizationLog,
) -> tuple[str, object]:
    """Assembles and writes one resolved patient's longitudinal record:
    merges the cluster's per-source identities into one canonical
    Patient, then harmonizes and writes every clinical resource from
    every source in the cluster, tagged with provenance and upserted
    idempotently. Returns (the canonical Patient's server-assigned id,
    the merged PatientIdentity)."""
    merged_identity, merge_log = merge_patient_identities(cluster)
    log.extend(merge_log)

    patient_resource, structural_log = map_patient_identity(merged_identity)
    log.extend(structural_log)

    dob_iso, dob_rule, dob_confidence = normalize_datetime(
        merged_identity.birth_date_raw, merged_identity.source.source_type
    )
    if dob_confidence > 0:
        patient_resource.birthDate = dob_iso
    log.add(
        HarmonizationLogEntry(
            stage="unit",
            source_type=merged_identity.source.source_type,
            source_file_ref=merged_identity.source.source_file_ref,
            resource_type="Patient",
            field="birthDate",
            original_value=merged_identity.birth_date_raw,
            harmonized_value=dob_iso,
            rule_applied=dob_rule,
            confidence=dob_confidence,
        )
    )

    patient_id = writer.upsert_by_identifier(
        patient_resource, RESOLVED_PATIENT_IDENTIFIER_SYSTEM, merged_identity.mrn
    )
    subject_reference = Reference(reference=f"Patient/{patient_id}")

    cluster_records = [records_by_node_key[_node_key(identity)] for identity in cluster]
    medication_candidates: dict[str, list[MedicationCandidate]] = defaultdict(list)

    for record in cluster_records:
        for condition in record.conditions:
            resource, structural_entries = map_condition(condition)
            resource, terminology_entries = map_condition_terminology(resource, condition.source)
            resource.subject = subject_reference
            log.extend(structural_entries)
            log.extend(terminology_entries)
            writer.write_with_provenance(resource, condition.source)

        for medication in record.medications:
            resource, structural_entries = map_medication(medication)
            resource, terminology_entries = map_medication_terminology(resource, medication.source)
            resource.subject = subject_reference
            log.extend(structural_entries)
            log.extend(terminology_entries)

            authored_raw = medication.authored_on_raw or medication.dispense_date_raw
            authored_iso, authored_rule, authored_confidence = normalize_datetime(
                authored_raw, medication.source.source_type
            )
            if authored_confidence > 0:
                resource.authoredOn = authored_iso
            log.add(
                HarmonizationLogEntry(
                    stage="unit",
                    source_type=medication.source.source_type,
                    source_file_ref=medication.source.source_file_ref,
                    resource_type="MedicationRequest",
                    field="authoredOn",
                    original_value=authored_raw,
                    harmonized_value=authored_iso,
                    rule_applied=authored_rule,
                    confidence=authored_confidence,
                )
            )

            writer.write_with_provenance(resource, medication.source)
            medication_candidates[medication.code].append(
                MedicationCandidate(resource=resource, source=medication.source, authored_on_iso=authored_iso)
            )

        for observation in record.observations:
            resource, structural_entries = map_observation(observation)
            resource, terminology_entries = map_observation_terminology(resource, observation.source)
            resource, unit_entries = map_observation_unit(
                resource, observation.unit_raw, observation.source, observation.unit_system_raw
            )
            resource.subject = subject_reference
            log.extend(structural_entries)
            log.extend(terminology_entries)
            log.extend(unit_entries)
            writer.write_with_provenance(resource, observation.source)

        for encounter in record.encounters:
            resource, structural_entries = map_encounter(encounter)
            resource.subject = subject_reference
            log.extend(structural_entries)
            writer.write_with_provenance(resource, encounter.source)

    _, conflict_entries = resolve_medication_conflicts_for_patient(dict(medication_candidates))
    log.extend(conflict_entries)

    return patient_id, merged_identity


def write_medication_reconciliation(base_url: str, resolved_patients: list, path: str) -> None:
    """Phase 5 deliverable: one deduplicated, chronologically ordered
    medication list per resolved patient, spanning all three sources --
    see analysis/medication_reconciliation.py."""
    sections = ["# Medication Reconciliation", ""]
    for patient_id, merged_identity in resolved_patients:
        display = f"{' '.join(merged_identity.given_names)} {merged_identity.family_name}".strip()
        events = reconcile_medications(base_url, patient_id)
        sections.append(render_medication_list_markdown(display, events))
        sections.append("")

    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(sections))


def run_pipeline() -> None:
    fhir_client = FHIRSourceClient()
    identities, records_by_node_key = ingest_all_sources(fhir_client)

    match_engine = get_engine()
    init_schema(match_engine)
    resolved_matches = resolve_matches(identities)
    persist_matches(match_engine, resolved_matches)

    clusters = cluster_identities(resolved_matches)

    log = HarmonizationLog()
    writer = HAPIFHIRWriter(fhir_client.base_url)

    resolved_patients = []  # (patient_fhir_id, merged_identity), sorted by MRN for determinism
    for cluster in clusters:
        patient_id, merged_identity = assemble_patient(cluster, records_by_node_key, writer, log)
        resolved_patients.append((patient_id, merged_identity))
    resolved_patients.sort(key=lambda pair: pair[1].mrn or "")

    harmonization_decisions_path = os.path.join(DOCS_DIR, "harmonization_decisions.md")
    write_harmonization_decisions(log, harmonization_decisions_path)

    medication_reconciliation_path = os.path.join(DOCS_DIR, "medication_reconciliation.md")
    write_medication_reconciliation(fhir_client.base_url, resolved_patients, medication_reconciliation_path)

    manifest_path = write_run_manifest()

    print(f"Assembled {len(clusters)} resolved patients from {len(identities)} source identities.")
    print(f"Wrote {harmonization_decisions_path} ({len(log)} decisions logged).")
    print(f"Wrote {medication_reconciliation_path}.")
    print(f"Wrote {manifest_path}.")


if __name__ == "__main__":
    run_pipeline()
