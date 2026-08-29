#!/usr/bin/env python3
"""Runs structural -> terminology -> unit harmonization over every record
from all three sources for the 5 fixture patients, resolves the
medication conflict(s) found, and writes docs/harmonization_decisions.md.

Per docs/BUILD_PLAN.md Phase 3e, this file is a generated, first-class
deliverable -- not hand-written -- so it is produced by this script
rather than edited directly. Requires the Docker stack (HAPI FHIR) to be
up: see scripts/bootstrap.sh.
"""

from __future__ import annotations

import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from common.config import CCDA_DOCS_DIR, DOCS_DIR, HL7V2_FEEDS_DIR  # noqa: E402
from harmonization.conflict_resolver import (  # noqa: E402
    MedicationCandidate,
    resolve_medication_conflicts_for_patient,
)
from harmonization.harmonization_log import HarmonizationLog, write_harmonization_decisions  # noqa: E402
from harmonization.structural_mapper import (  # noqa: E402
    map_condition,
    map_encounter,
    map_medication,
    map_observation,
    map_patient_identity,
)
from harmonization.terminology_mapper import (  # noqa: E402
    map_condition_terminology,
    map_medication_terminology,
    map_observation_terminology,
)
from harmonization.unit_mapper import map_observation_unit, normalize_datetime  # noqa: E402
from ingestion.ccda_parser import parse_ccda_file  # noqa: E402
from ingestion.fhir_client import FHIRSourceClient, seed_fixture_patients  # noqa: E402
from ingestion.hl7v2_parser import parse_hl7v2_file  # noqa: E402


def harmonize_patient_record(record, log: HarmonizationLog, medication_candidates: dict) -> None:
    _, entries = map_patient_identity(record.identity)
    log.extend(entries)

    for condition in record.conditions:
        resource, entries = map_condition(condition)
        resource, term_entries = map_condition_terminology(resource, condition.source)
        log.extend(entries)
        log.extend(term_entries)

    for medication in record.medications:
        resource, entries = map_medication(medication)
        resource, term_entries = map_medication_terminology(resource, medication.source)
        log.extend(entries)
        log.extend(term_entries)

        source_type = medication.source.source_type
        authored_raw = medication.authored_on_raw or medication.dispense_date_raw
        authored_iso, _, _ = normalize_datetime(authored_raw, source_type)
        medication_candidates[medication.code].append(
            MedicationCandidate(resource=resource, source=medication.source, authored_on_iso=authored_iso)
        )

    for observation in record.observations:
        resource, entries = map_observation(observation)
        resource, term_entries = map_observation_terminology(resource, observation.source)
        resource, unit_entries = map_observation_unit(
            resource, observation.unit_raw, observation.source, observation.unit_system_raw
        )
        log.extend(entries)
        log.extend(term_entries)
        log.extend(unit_entries)

    for encounter in record.encounters:
        resource, entries = map_encounter(encounter)
        log.extend(entries)


def main() -> None:
    fhir_client = FHIRSourceClient()
    patient_ids = seed_fixture_patients(fhir_client)

    log = HarmonizationLog()

    for base_name in sorted(patient_ids):
        fhir_id = patient_ids[base_name]
        medication_candidates: dict[str, list[MedicationCandidate]] = defaultdict(list)

        fhir_record = fhir_client.fetch_patient_record(fhir_id)
        harmonize_patient_record(fhir_record, log, medication_candidates)

        ccda_path = os.path.join(CCDA_DOCS_DIR, f"{base_name}.xml")
        harmonize_patient_record(parse_ccda_file(ccda_path), log, medication_candidates)

        adt_path = os.path.join(HL7V2_FEEDS_DIR, f"{base_name}_adt_a01.hl7")
        harmonize_patient_record(parse_hl7v2_file(adt_path), log, medication_candidates)

        oru_path = os.path.join(HL7V2_FEEDS_DIR, f"{base_name}_oru_r01.hl7")
        if os.path.isfile(oru_path):
            harmonize_patient_record(parse_hl7v2_file(oru_path), log, medication_candidates)

        rds_path = os.path.join(HL7V2_FEEDS_DIR, f"{base_name}_rds_o13.hl7")
        if os.path.isfile(rds_path):
            harmonize_patient_record(parse_hl7v2_file(rds_path), log, medication_candidates)

        _, conflict_entries = resolve_medication_conflicts_for_patient(dict(medication_candidates))
        log.extend(conflict_entries)

    output_path = os.path.join(DOCS_DIR, "harmonization_decisions.md")
    write_harmonization_decisions(log, output_path)
    print(f"Wrote {output_path} ({len(log)} decisions logged)")


if __name__ == "__main__":
    main()
