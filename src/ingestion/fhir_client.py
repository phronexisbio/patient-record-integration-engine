"""Pulls Patient/Encounter/Observation/Condition/MedicationRequest from a
FHIR R4 server into the common intermediate representation
(src/common/models.py).

Per docs/BUILD_PLAN.md Phase 1, this module is deliberately "dumb": for
each resource it extracts whatever the server returns -- a code, a unit,
a raw ISO 8601 timestamp -- without deciding whether that code is "the
right" vocabulary or reconciling it against another source. That is
src/harmonization/'s job (Phase 3), even though FHIR-native data usually
already carries standard codes, which harmonization is expected to mostly
pass through unchanged.

Uses fhirclient (SMART on FHIR's Python client) for reads/searches, and
plain REST (requests) to load a Synthea transaction bundle into the test
server -- fhirclient has no clean transaction-bundle API, and the build
plan allows raw REST calls as this module's complement/alternative.
"""

from __future__ import annotations

import os

import requests
from fhirclient import client as fhir_client_lib
import fhirclient.models.condition as fhir_condition
import fhirclient.models.encounter as fhir_encounter
import fhirclient.models.medicationrequest as fhir_medicationrequest
import fhirclient.models.observation as fhir_observation
import fhirclient.models.patient as fhir_patient

from common.config import FHIR_BASE_URL
from common.fixture_selection import FHIR_DIR, base_name_for, load_bundle, select_patients
from common.models import (
    ConditionRecord,
    EncounterRecord,
    IngestedPatientRecord,
    MedicationRecord,
    ObservationRecord,
    PatientIdentity,
    SourceRef,
)

SYNTHEA_IDENTIFIER_SYSTEM = "https://github.com/synthetichealth/synthea"


class FHIRSourceClient:
    def __init__(self, base_url: str = FHIR_BASE_URL):
        self.base_url = base_url
        self._smart = fhir_client_lib.FHIRClient(
            settings={"app_id": "patient_record_integration_engine", "api_base": base_url}
        )

    @property
    def server(self):
        return self._smart.server

    def load_bundle(self, bundle: dict) -> dict:
        """POSTs a FHIR transaction bundle to the server (used to seed the
        test server with Synthea-native data, simulating a real EHR's
        FHIR API for ingestion to pull from)."""
        response = requests.post(
            self.base_url,
            json=bundle,
            headers={"Content-Type": "application/fhir+json"},
            timeout=60,
        )
        response.raise_for_status()
        return response.json()

    def find_patient_fhir_id(self, synthea_patient_uuid: str) -> str | None:
        response = requests.get(
            f"{self.base_url}/Patient",
            params={"identifier": f"{SYNTHEA_IDENTIFIER_SYSTEM}|{synthea_patient_uuid}"},
            timeout=30,
        )
        response.raise_for_status()
        bundle = response.json()
        entries = bundle.get("entry", [])
        return entries[0]["resource"]["id"] if entries else None

    def _resource_source(self, resource_type: str, resource_id: str) -> SourceRef:
        """Each clinical resource gets its own source_file_ref (the FHIR
        resource's own type+id, not the Patient's) -- this is what makes
        it a stable, resource-unique provenance/upsert key downstream
        (src/assembly/provenance.py). A shared per-patient source_file_ref
        would collide every one of a patient's many Observations onto the
        same identifier."""
        return SourceRef(
            source_type="fhir",
            source_file_ref=f"{self.base_url}#{resource_type}/{resource_id}",
            message_or_document_id=resource_id,
        )

    def fetch_patient_record(self, patient_fhir_id: str) -> IngestedPatientRecord:
        patient_source = self._resource_source("Patient", patient_fhir_id)

        patient = fhir_patient.Patient.read(patient_fhir_id, self.server)
        identity = self._identity_from_patient(patient, patient_source)

        encounters = [
            self._encounter_from_resource(e, self._resource_source("Encounter", e.id))
            for e in fhir_encounter.Encounter.where(struct={"patient": patient_fhir_id}).perform_resources_iter(self.server)
        ]
        conditions = [
            self._condition_from_resource(c, self._resource_source("Condition", c.id))
            for c in fhir_condition.Condition.where(struct={"patient": patient_fhir_id}).perform_resources_iter(self.server)
        ]
        medications = [
            self._medication_from_resource(m, self._resource_source("MedicationRequest", m.id))
            for m in fhir_medicationrequest.MedicationRequest.where(struct={"patient": patient_fhir_id}).perform_resources_iter(self.server)
        ]
        observations = [
            self._observation_from_resource(o, self._resource_source("Observation", o.id))
            for o in fhir_observation.Observation.where(struct={"patient": patient_fhir_id}).perform_resources_iter(self.server)
            if o.valueQuantity is not None
        ]

        return IngestedPatientRecord(
            identity=identity,
            conditions=conditions,
            medications=medications,
            observations=observations,
            encounters=encounters,
        )

    @staticmethod
    def _identity_from_patient(patient, source: SourceRef) -> PatientIdentity:
        name = patient.name[0]
        address = patient.address[0] if patient.address else None
        phone = next((t.value for t in (patient.telecom or []) if t.system == "phone"), "")

        mrn = None
        ssn = None
        for identifier in patient.identifier or []:
            type_codes = [c.code for c in (identifier.type.coding if identifier.type else [])]
            if "SS" in type_codes:
                ssn = identifier.value
            elif "MR" in type_codes:
                mrn = identifier.value

        return PatientIdentity(
            source=source,
            mrn=mrn,
            ssn=ssn,
            family_name=name.family or "",
            given_names=list(name.given or []),
            gender_raw=patient.gender or "",
            birth_date_raw=patient.birthDate.isostring if patient.birthDate else "",
            address_line=address.line[0] if address and address.line else "",
            city=address.city if address else "",
            state=address.state if address else "",
            postal_code=address.postalCode if address else "",
            phone=phone,
        )

    @staticmethod
    def _encounter_from_resource(encounter, source: SourceRef) -> EncounterRecord:
        period = encounter.period
        return EncounterRecord(
            source=source,
            encounter_id=encounter.id,
            class_or_type_raw=encounter.class_fhir.code if encounter.class_fhir else "",
            period_start_raw=period.start.isostring if period and period.start else "",
            period_end_raw=period.end.isostring if period and period.end else "",
            status_raw=encounter.status or "",
        )

    @staticmethod
    def _condition_from_resource(condition, source: SourceRef) -> ConditionRecord:
        coding = condition.code.coding[0] if condition.code and condition.code.coding else None
        onset = getattr(condition, "onsetDateTime", None)
        clinical_status = condition.clinicalStatus.coding[0].code if condition.clinicalStatus and condition.clinicalStatus.coding else ""
        return ConditionRecord(
            source=source,
            code=coding.code if coding else "",
            code_system_raw=coding.system if coding else "",
            display=coding.display if coding else "",
            onset_date_raw=onset.isostring if onset else "",
            status_raw=clinical_status,
        )

    @staticmethod
    def _medication_from_resource(medication_request, source: SourceRef) -> MedicationRecord:
        coding = (
            medication_request.medicationCodeableConcept.coding[0]
            if medication_request.medicationCodeableConcept and medication_request.medicationCodeableConcept.coding
            else None
        )
        authored_on = medication_request.authoredOn
        return MedicationRecord(
            source=source,
            code=coding.code if coding else "",
            code_system_raw=coding.system if coding else "",
            display=coding.display if coding else "",
            status_raw=medication_request.status or "",
            authored_on_raw=authored_on.isostring if authored_on else "",
        )

    @staticmethod
    def _observation_from_resource(observation, source: SourceRef) -> ObservationRecord:
        coding = observation.code.coding[0] if observation.code and observation.code.coding else None
        effective = getattr(observation, "effectiveDateTime", None)
        value_quantity = observation.valueQuantity
        return ObservationRecord(
            source=source,
            code=coding.code if coding else "",
            code_system_raw=coding.system if coding else "",
            display=coding.display if coding else "",
            value_raw=str(value_quantity.value) if value_quantity else "",
            unit_raw=value_quantity.unit or value_quantity.code or "" if value_quantity else "",
            unit_system_raw=value_quantity.system or "" if value_quantity else "",
            effective_datetime_raw=effective.isostring if effective else "",
            status_raw=observation.status or "",
        )


def seed_fixture_patients(fhir_client: FHIRSourceClient) -> dict[str, str]:
    """Ensures the same deterministically-selected patients used by
    scripts/generate_fixtures.py exist on the FHIR server, so it has data
    for exactly the patients that also have HL7v2/CCDA fixtures. Returns
    a mapping of base_name -> server-assigned Patient FHIR id.

    Idempotent: a patient already present (by its Synthea UUID
    identifier) is reused rather than re-loaded -- the bundle's own
    entries are plain POSTs with server-assigned ids, so re-POSTing an
    already-loaded bundle would create a second, duplicate copy of that
    patient's entire record on every call (Section 0b requires the
    pipeline, which calls this as its ingestion step, to upsert rather
    than duplicate on re-run).
    """
    patient_bundles = {filename: load_bundle(filename) for filename in select_patients(limit=5)}
    already_present = {}
    for filename, bundle in patient_bundles.items():
        patient_resource = next(e["resource"] for e in bundle["entry"] if e["resource"]["resourceType"] == "Patient")
        fhir_id = fhir_client.find_patient_fhir_id(patient_resource["id"])
        if fhir_id is not None:
            already_present[filename] = fhir_id

    if len(already_present) < len(patient_bundles):
        for supporting_file in ("hospitalInformation.json", "practitionerInformation.json"):
            path = os.path.join(FHIR_DIR, supporting_file)
            if os.path.isfile(path):
                fhir_client.load_bundle(load_bundle(supporting_file))

    patient_ids: dict[str, str] = {}
    for filename, bundle in patient_bundles.items():
        if filename in already_present:
            patient_ids[base_name_for(filename)] = already_present[filename]
            continue
        fhir_client.load_bundle(bundle)
        patient_resource = next(e["resource"] for e in bundle["entry"] if e["resource"]["resourceType"] == "Patient")
        fhir_id = fhir_client.find_patient_fhir_id(patient_resource["id"])
        if fhir_id is not None:
            patient_ids[base_name_for(filename)] = fhir_id
    return patient_ids
