"""Deterministic selection of the patients used for the derived
HL7v2/CCDA/FHIR-seed fixture set. A single source of truth so
scripts/generate_fixtures.py and src/ingestion/fhir_client.py's seeding
step never drift apart on which patients they mean by "the 5 fixture
patients".
"""

from __future__ import annotations

import json
import os
from collections import Counter

from common.config import SYNTHEA_RAW_DIR

FHIR_DIR = os.path.join(SYNTHEA_RAW_DIR, "fhir")

# Bundles that sit alongside per-patient bundles but aren't patients.
NON_PATIENT_BUNDLES = {"practitionerInformation.json", "hospitalInformation.json"}


def load_bundle(filename: str) -> dict:
    with open(os.path.join(FHIR_DIR, filename), encoding="utf-8") as fh:
        return json.load(fh)


def resources_of_type(bundle: dict, resource_type: str) -> list[dict]:
    return [e["resource"] for e in bundle["entry"] if e["resource"]["resourceType"] == resource_type]


def select_patients(limit: int = 5) -> list[str]:
    """Deterministic selection: sorted filenames, alive patients with
    >=3 encounters, >=1 condition, >=1 medication request."""
    candidates = []
    for filename in sorted(os.listdir(FHIR_DIR)):
        if not filename.endswith(".json") or filename in NON_PATIENT_BUNDLES:
            continue
        bundle = load_bundle(filename)
        patients = resources_of_type(bundle, "Patient")
        if not patients:
            continue
        patient = patients[0]
        if "deceasedDateTime" in patient or "deceasedBoolean" in patient:
            continue
        counts = Counter(e["resource"]["resourceType"] for e in bundle["entry"])
        if counts.get("Encounter", 0) >= 3 and counts.get("Condition", 0) >= 1 and counts.get("MedicationRequest", 0) >= 1:
            candidates.append(filename)
        if len(candidates) == limit:
            break
    return candidates


def base_name_for(filename: str) -> str:
    """Derived-fixture slug for a patient, e.g. arnold338_hartmann983.

    Built from the actual Patient resource's first given name + family
    name rather than parsed out of the filename -- Synthea's bundle
    filenames are ``{given}_{...middle given names...}_{family}_{uuid}``,
    so a fixed "first two tokens" split silently picks up a middle given
    name instead of the family name for any patient with more than one
    given name (e.g. Amber507_Isa815_Homenick806_<uuid>.json)."""
    bundle = load_bundle(filename)
    patient = resources_of_type(bundle, "Patient")[0]
    name = patient["name"][0]
    given = name.get("given", [""])[0]
    family = name.get("family", "")
    return f"{given}_{family}".lower()
