#!/usr/bin/env python3
"""Derive HL7v2 and CCDA fixtures from the committed Synthea FHIR cohort.

Per docs/BUILD_PLAN.md Phase 0, this script picks a small, deterministic
subset of patients from data/synthea_raw/fhir/ and produces:

  - data/hl7v2_feeds/<patient>_adt_a01.hl7   (ADT^A01 admit message)
  - data/hl7v2_feeds/<patient>_oru_r01.hl7   (ORU^R01 lab result message)
  - data/ccda_docs/<patient>.xml             (simplified C-CDA document)

Each patient is given a *documented* discrepancy profile relative to the
FHIR source (different name spelling, missing SSN, different DOB
precision/format, or a conflicting medication status) so that identity
resolution (Phase 2) and harmonization (Phase 3) have real work to do, per
Section 0 of the build plan ("never silently applied").

Deterministic: patient selection is a fixed sort + filter over the
committed cohort (no randomness), so re-running this script against the
same data/synthea_raw/ produces byte-identical output. This script is a
one-time data-prep tool, not part of the runtime pipeline -- its output is
committed to data/hl7v2_feeds/ and data/ccda_docs/ as a fixed fixture set.
"""

from __future__ import annotations

import json
import os
import sys
from collections import Counter
from datetime import datetime, timezone
from xml.sax.saxutils import escape

from hl7apy.core import Message

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from common.config import SYNTHEA_RAW_DIR, HL7V2_FEEDS_DIR, CCDA_DOCS_DIR  # noqa: E402

FHIR_DIR = os.path.join(SYNTHEA_RAW_DIR, "fhir")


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
        if not filename.endswith(".json"):
            continue
        bundle = load_bundle(filename)
        patient = resources_of_type(bundle, "Patient")[0]
        if "deceasedDateTime" in patient or "deceasedBoolean" in patient:
            continue
        counts = Counter(e["resource"]["resourceType"] for e in bundle["entry"])
        if counts.get("Encounter", 0) >= 3 and counts.get("Condition", 0) >= 1 and counts.get("MedicationRequest", 0) >= 1:
            candidates.append(filename)
        if len(candidates) == limit:
            break
    return candidates


def get_identifier(patient: dict, type_code: str) -> str | None:
    for ident in patient.get("identifier", []):
        for coding in ident.get("type", {}).get("coding", []):
            if coding.get("code") == type_code:
                return ident["value"]
    return None


def patient_identity(patient: dict) -> dict:
    name = patient["name"][0]
    address = patient.get("address", [{}])[0]
    return {
        "mrn": get_identifier(patient, "MR") or patient["id"],
        "ssn": get_identifier(patient, "SS"),
        "family": name.get("family", ""),
        "given": list(name.get("given", [])),
        "gender": patient.get("gender", "unknown"),
        "birth_date": patient.get("birthDate", ""),
        "phone": next((t["value"] for t in patient.get("telecom", []) if t.get("system") == "phone"), ""),
        "address_line": address.get("line", [""])[0] if address.get("line") else "",
        "city": address.get("city", ""),
        "state": address.get("state", ""),
        "zip": address.get("postalCode", ""),
    }


def hl7_dob(birth_date: str, with_time: bool) -> str:
    """HL7v2 TS datatype: YYYYMMDD, or with a time+timezone component."""
    compact = birth_date.replace("-", "")
    if with_time:
        return f"{compact}000000-0500"
    return compact


def pick_observation(bundle: dict) -> dict | None:
    for obs in resources_of_type(bundle, "Observation"):
        code = obs.get("code", {}).get("coding", [{}])[0]
        if code.get("system") == "http://loinc.org" and "valueQuantity" in obs:
            return obs
    return None


def pick_condition(bundle: dict) -> dict | None:
    conditions = resources_of_type(bundle, "Condition")
    return conditions[0] if conditions else None


def pick_medication_request(bundle: dict) -> dict | None:
    meds = resources_of_type(bundle, "MedicationRequest")
    return meds[0] if meds else None


# ---------------------------------------------------------------------------
# HL7v2 message builders
# ---------------------------------------------------------------------------

def build_adt_a01(identity: dict, control_id: str, msh_9: str = "ADT^A01^ADT_A01") -> str:
    m = Message("ADT_A01", version="2.5.1")
    m.msh.msh_3 = "SENDING_APP"
    m.msh.msh_4 = "SENDING_FACILITY"
    m.msh.msh_5 = "RECEIVING_APP"
    m.msh.msh_6 = "RECEIVING_FACILITY"
    m.msh.msh_7 = "20260828120000-0500"
    m.msh.msh_9 = msh_9
    m.msh.msh_10 = control_id
    m.msh.msh_11 = "P"
    m.msh.msh_12 = "2.5.1"

    m.add_segment("EVN")
    m.evn.evn_1 = "A01"
    m.evn.evn_2 = "20260828120000-0500"

    m.add_segment("PID")
    m.pid.pid_1 = "1"
    m.pid.pid_3 = identity["mrn"]
    m.pid.pid_5.pid_5_1 = identity["family"]
    for i, given in enumerate(identity["given"]):
        if i == 0:
            m.pid.pid_5.pid_5_2 = given
        elif i == 1:
            m.pid.pid_5.pid_5_3 = given
    m.pid.pid_7 = identity["dob_hl7"]
    m.pid.pid_8 = {"male": "M", "female": "F"}.get(identity["gender"], "U")
    m.pid.pid_11.pid_11_1 = identity["address_line"]
    m.pid.pid_11.pid_11_3 = identity["city"]
    m.pid.pid_11.pid_11_4 = identity["state"]
    m.pid.pid_11.pid_11_5 = identity["zip"]
    m.pid.pid_13 = identity["phone"]
    if identity.get("ssn"):
        m.pid.pid_19 = identity["ssn"]

    m.add_segment("PV1")
    m.pv1.pv1_1 = "1"
    m.pv1.pv1_2 = "I"
    m.pv1.pv1_19 = identity["mrn"]

    return m.to_er7()


def build_oru_r01(identity: dict, observation: dict, control_id: str) -> str:
    m = Message("ORU_R01", version="2.5.1")
    m.msh.msh_3 = "LAB_SYSTEM"
    m.msh.msh_4 = "LAB_FACILITY"
    m.msh.msh_5 = "RECEIVING_APP"
    m.msh.msh_6 = "RECEIVING_FACILITY"
    m.msh.msh_7 = "20260828130000-0500"
    m.msh.msh_9 = "ORU^R01^ORU_R01"
    m.msh.msh_10 = control_id
    m.msh.msh_11 = "P"
    m.msh.msh_12 = "2.5.1"

    group = m.add_group("ORU_R01_PATIENT_RESULT")
    pid_group = group.add_group("ORU_R01_PATIENT")
    pid_group.add_segment("PID")
    pid_group.pid.pid_3 = identity["mrn"]
    pid_group.pid.pid_5.pid_5_1 = identity["family"]
    if identity["given"]:
        pid_group.pid.pid_5.pid_5_2 = identity["given"][0]
    pid_group.pid.pid_7 = identity["dob_hl7"]
    pid_group.pid.pid_8 = {"male": "M", "female": "F"}.get(identity["gender"], "U")

    order_group = group.add_group("ORU_R01_ORDER_OBSERVATION")
    order_group.add_segment("OBR")
    order_group.obr.obr_1 = "1"
    order_group.obr.obr_4.obr_4_1 = observation["code"]["coding"][0]["code"]
    order_group.obr.obr_4.obr_4_2 = observation["code"]["coding"][0].get("display", "")
    order_group.obr.obr_4.obr_4_3 = "LN"
    order_group.obr.obr_7 = observation.get("effectiveDateTime", "").replace("-", "").replace(":", "").replace("T", "")[:14]

    obs_group = order_group.add_group("ORU_R01_OBSERVATION")
    obs_group.add_segment("OBX")
    obs_group.obx.obx_1 = "1"
    obs_group.obx.obx_2 = "NM"
    obs_group.obx.obx_3.obx_3_1 = observation["code"]["coding"][0]["code"]
    obs_group.obx.obx_3.obx_3_2 = observation["code"]["coding"][0].get("display", "")
    obs_group.obx.obx_3.obx_3_3 = "LN"
    obs_group.obx.obx_5 = str(observation["valueQuantity"]["value"])
    obs_group.obx.obx_6 = observation["valueQuantity"].get("unit", observation["valueQuantity"].get("code", ""))
    obs_group.obx.obx_11 = "F"

    return m.to_er7()


def build_rds_o13(identity: dict, medication: dict, control_id: str) -> str:
    """Pharmacy dispense event: the "pharmacy-fill event" fixture used by
    Phase 5's medication reconciliation (Phase 5 needs a fill event
    distinct from the FHIR API's *active* MedicationRequest and the CCDA's
    *historical* medication list entry)."""
    m = Message("RDS_O13", version="2.5.1")
    m.msh.msh_3 = "PHARMACY_SYSTEM"
    m.msh.msh_4 = "PHARMACY_FACILITY"
    m.msh.msh_5 = "RECEIVING_APP"
    m.msh.msh_6 = "RECEIVING_FACILITY"
    m.msh.msh_7 = "20260828140000-0500"
    m.msh.msh_9 = "RDS^O13^RDS_O13"
    m.msh.msh_10 = control_id
    m.msh.msh_11 = "P"
    m.msh.msh_12 = "2.5.1"

    patient_group = m.add_group("RDS_O13_PATIENT")
    patient_group.add_segment("PID")
    patient_group.pid.pid_3 = identity["mrn"]
    patient_group.pid.pid_5.pid_5_1 = identity["family"]
    if identity["given"]:
        patient_group.pid.pid_5.pid_5_2 = identity["given"][0]
    patient_group.pid.pid_7 = identity["dob_hl7"]
    patient_group.pid.pid_8 = {"male": "M", "female": "F"}.get(identity["gender"], "U")

    order_group = m.add_group("RDS_O13_ORDER")
    order_group.add_segment("ORC")
    order_group.orc.orc_1 = "RE"

    coding = medication["medicationCodeableConcept"]["coding"][0]
    encoding_group = order_group.add_group("RDS_O13_ENCODING")
    encoding_group.add_segment("RXE")
    encoding_group.rxe.rxe_2.rxe_2_1 = coding["code"]
    encoding_group.rxe.rxe_2.rxe_2_2 = coding.get("display", "")
    encoding_group.rxe.rxe_2.rxe_2_3 = "RXNORM"

    order_group.add_segment("RXD")
    order_group.rxd.rxd_1 = "1"
    order_group.rxd.rxd_2.rxd_2_1 = coding["code"]
    order_group.rxd.rxd_2.rxd_2_2 = coding.get("display", "")
    order_group.rxd.rxd_2.rxd_2_3 = "RXNORM"
    order_group.rxd.rxd_3 = "20260827120000-0500"
    order_group.rxd.rxd_4 = "30"

    return m.to_er7()


# ---------------------------------------------------------------------------
# CCDA builder (simplified but structurally representative C-CDA)
# ---------------------------------------------------------------------------

CCDA_TEMPLATE = """<?xml version="1.0" encoding="UTF-8"?>
<ClinicalDocument xmlns="urn:hl7-org:v3" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
  <realmCode code="US"/>
  <typeId root="2.16.840.1.113883.1.3" extension="POCD_HD000040"/>
  <templateId root="2.16.840.1.113883.10.20.22.1.2"/>
  <id root="{doc_id}"/>
  <code code="34133-9" codeSystem="2.16.840.1.113883.6.1" displayName="Summarization of Episode Note"/>
  <title>Continuity of Care Document</title>
  <effectiveTime value="{effective_time}"/>
  <confidentialityCode code="N" codeSystem="2.16.840.1.113883.5.25"/>
  <recordTarget>
    <patientRole>
      <id root="2.16.840.1.113883.19.5" extension="{mrn}"/>
      {ssn_id}
      <addr>
        <streetAddressLine>{address_line}</streetAddressLine>
        <city>{city}</city>
        <state>{state}</state>
        <postalCode>{zip}</postalCode>
      </addr>
      <telecom value="tel:{phone}" use="HP"/>
      <patient>
        <name>
          <given>{given_name}</given>
          <family>{family_name}</family>
        </name>
        <administrativeGenderCode code="{gender_code}" codeSystem="2.16.840.1.113883.5.1"/>
        <birthTime value="{birth_time}"/>
      </patient>
    </patientRole>
  </recordTarget>
  <component>
    <structuredBody>
      <component>
        <section>
          <templateId root="2.16.840.1.113883.10.20.22.2.5.1"/>
          <code code="11450-4" codeSystem="2.16.840.1.113883.6.1" displayName="Problem List"/>
          <title>Problems</title>
          <entry>
            <act classCode="ACT" moodCode="EVN">
              <entryRelationship typeCode="SUBJ">
                <observation classCode="OBS" moodCode="EVN">
                  <templateId root="2.16.840.1.113883.10.20.22.4.4"/>
                  <code code="55607006" codeSystem="2.16.840.1.113883.6.96" displayName="Problem"/>
                  <effectiveTime>
                    <low value="{condition_onset}"/>
                  </effectiveTime>
                  <value xsi:type="CD" code="{condition_code}" codeSystem="2.16.840.1.113883.6.96" codeSystemName="SNOMED CT" displayName="{condition_display}"/>
                </observation>
              </entryRelationship>
            </act>
          </entry>
        </section>
      </component>
      <component>
        <section>
          <templateId root="2.16.840.1.113883.10.20.22.2.1.1"/>
          <code code="10160-0" codeSystem="2.16.840.1.113883.6.1" displayName="Medication List"/>
          <title>Medications</title>
          <entry>
            <substanceAdministration classCode="SBADM" moodCode="EVN">
              <templateId root="2.16.840.1.113883.10.20.22.4.16"/>
              <statusCode code="{medication_status}"/>
              <effectiveTime>
                <low value="{medication_start}"/>
              </effectiveTime>
              <consumable>
                <manufacturedProduct classCode="MANU">
                  <templateId root="2.16.840.1.113883.10.20.22.4.23"/>
                  <manufacturedMaterial>
                    <code code="{medication_code}" codeSystem="2.16.840.1.113883.6.88" codeSystemName="RxNorm" displayName="{medication_display}"/>
                  </manufacturedMaterial>
                </manufacturedProduct>
              </consumable>
            </substanceAdministration>
          </entry>
        </section>
      </component>
      <component>
        <section>
          <templateId root="2.16.840.1.113883.10.20.22.2.6.1"/>
          <code code="48765-2" codeSystem="2.16.840.1.113883.6.1" displayName="Allergies"/>
          <title>Allergies</title>
          <text>No known allergies.</text>
        </section>
      </component>
      <component>
        <section>
          <templateId root="2.16.840.1.113883.10.20.22.2.22.1"/>
          <code code="46240-8" codeSystem="2.16.840.1.113883.6.1" displayName="Encounters"/>
          <title>Encounters</title>
          <entry>
            <encounter classCode="ENC" moodCode="EVN">
              <templateId root="2.16.840.1.113883.10.20.22.4.49"/>
              <id root="{encounter_id}"/>
              <code code="185349003" codeSystem="2.16.840.1.113883.6.96" displayName="Encounter for check up"/>
              <effectiveTime value="{encounter_time}"/>
            </encounter>
          </entry>
        </section>
      </component>
    </structuredBody>
  </component>
</ClinicalDocument>
"""


def build_ccda(identity: dict, condition: dict, medication: dict, encounter: dict, ssn_present: bool) -> str:
    cond_coding = condition["code"]["coding"][0] if condition else {"code": "unknown", "display": "Unknown"}
    med_coding = medication["medicationCodeableConcept"]["coding"][0] if medication else {"code": "unknown", "display": "Unknown"}
    med_status = "completed" if identity.get("medication_status_override") else medication.get("status", "active") if medication else "active"

    ssn_id_xml = ""
    if ssn_present and identity.get("ssn"):
        ssn_id_xml = f'<id root="2.16.840.1.113883.4.1" extension="{escape(identity["ssn"])}"/>'

    return CCDA_TEMPLATE.format(
        doc_id=identity["mrn"],
        effective_time="20260828",
        mrn=escape(identity["mrn"]),
        ssn_id=ssn_id_xml,
        address_line=escape(identity["address_line"]),
        city=escape(identity["city"]),
        state=escape(identity["state"]),
        zip=escape(identity["zip"]),
        phone=escape(identity["phone"]),
        given_name=escape(identity["given_ccda"]),
        family_name=escape(identity["family_ccda"]),
        gender_code={"male": "M", "female": "F"}.get(identity["gender"], "UN"),
        birth_time=identity["dob_ccda"],
        condition_onset=(condition.get("onsetDateTime", "20260101") if condition else "20260101").replace("-", "")[:8],
        condition_code=cond_coding["code"],
        condition_display=escape(cond_coding.get("display", "")),
        medication_status=med_status,
        medication_start=(medication.get("authoredOn", "20260101") if medication else "20260101").replace("-", "")[:8],
        medication_code=med_coding["code"],
        medication_display=escape(med_coding.get("display", "")),
        encounter_id=(encounter.get("id", "unknown") if encounter else "unknown"),
        encounter_time=(encounter.get("period", {}).get("start", "20260101") if encounter else "20260101").replace("-", "").replace(":", "").replace("T", "")[:14],
    )


# ---------------------------------------------------------------------------
# Discrepancy profiles: one per selected patient, documented explicitly
# ---------------------------------------------------------------------------

def apply_discrepancy_profile(index: int, identity: dict) -> dict:
    """Mutates a copy of `identity` with source-specific variants and
    returns it. `index` selects a fixed, documented profile (0-4)."""
    identity = dict(identity)
    identity["given_ccda"] = identity["given"][0] if identity["given"] else ""
    identity["family_ccda"] = identity["family"]
    identity["dob_hl7"] = hl7_dob(identity["birth_date"], with_time=False)
    identity["dob_ccda"] = identity["birth_date"].replace("-", "")

    if index == 0:
        # Profile: missing SSN in CCDA (HL7v2 has it). Name/DOB agree
        # exactly across sources -> should resolve via deterministic MRN
        # match even without SSN corroboration.
        identity["ssn_present_in_ccda"] = False
    elif index == 1:
        # Profile: SSN missing from HL7v2 entirely (common in real ADT
        # feeds for privacy reasons) -> forces probabilistic fallback
        # (name + DOB + address) since no strong identifier is common to
        # both HL7v2 and CCDA/FHIR.
        identity["ssn"] = None
        identity["ssn_present_in_ccda"] = True
    elif index == 2:
        # Profile: different name spelling between sources (diacritic
        # dropped in the HL7v2 feed, a realistic ASCII-transliteration
        # data-entry issue) -> probabilistic name matching must handle it.
        identity["family"] = _strip_diacritics(identity["family"])
        identity["ssn_present_in_ccda"] = True
    elif index == 3:
        # Profile: DOB formatting differs in precision between sources.
        # HL7v2 carries a full timestamp with time + timezone; CCDA
        # carries a bare date. Same underlying value -> harmonization's
        # date/time normalizer (Phase 3c) must reconcile precision, not
        # identity resolution.
        identity["dob_hl7"] = hl7_dob(identity["birth_date"], with_time=True)
        identity["ssn_present_in_ccda"] = True
    else:
        # Profile: conflicting medication status between sources (CCDA
        # marks it completed/historical while the FHIR-native bundle has
        # it active) -> feeds Phase 3d's conflict resolver and Phase 5's
        # medication reconciliation, which also gets a distinct HL7v2
        # pharmacy-fill (RDS^O13) event for the same drug.
        identity["ssn_present_in_ccda"] = True
        identity["medication_status_override"] = True

    return identity


def _strip_diacritics(text: str) -> str:
    import unicodedata

    normalized = unicodedata.normalize("NFKD", text)
    return "".join(c for c in normalized if not unicodedata.combining(c))


DISCREPANCY_NOTES = {
    0: "missing SSN identifier in the CCDA document (HL7v2 has it) -- deterministic MRN match should still succeed",
    1: "missing SSN identifier in the HL7v2 feed entirely -- forces probabilistic (name+DOB+address) matching",
    2: "diacritic dropped from family name in the HL7v2 feed (Chavarria vs Chavarría) -- probabilistic name matching must handle it",
    3: "DOB formatted with full timestamp+timezone in HL7v2 vs bare date in CCDA -- same value, different precision, exercises harmonization's date normalizer",
    4: "medication status conflict: CCDA marks the drug completed/historical while the FHIR-native bundle has it active, plus a distinct HL7v2 pharmacy-fill (RDS^O13) event for the same drug -- exercises conflict resolution and medication reconciliation",
}


def main() -> None:
    os.makedirs(HL7V2_FEEDS_DIR, exist_ok=True)
    os.makedirs(CCDA_DOCS_DIR, exist_ok=True)

    patients = select_patients(limit=5)
    manifest_lines = ["# Fixture Discrepancy Manifest", "", "Generated by scripts/generate_fixtures.py -- deterministic, no randomness.", ""]

    for index, filename in enumerate(sorted(patients)):
        bundle = load_bundle(filename)
        patient = resources_of_type(bundle, "Patient")[0]
        identity = patient_identity(patient)
        identity = apply_discrepancy_profile(index, identity)

        slug = filename[: -len(".json")].split("_")
        base_name = "_".join(slug[:2]).lower()

        control_id = f"{base_name}-adt"
        adt_msg = build_adt_a01(identity, control_id=control_id)
        with open(os.path.join(HL7V2_FEEDS_DIR, f"{base_name}_adt_a01.hl7"), "w", encoding="utf-8", newline="\r") as fh:
            fh.write(adt_msg)

        observation = pick_observation(bundle)
        if observation is not None:
            control_id = f"{base_name}-oru"
            oru_msg = build_oru_r01(identity, observation, control_id=control_id)
            with open(os.path.join(HL7V2_FEEDS_DIR, f"{base_name}_oru_r01.hl7"), "w", encoding="utf-8", newline="\r") as fh:
                fh.write(oru_msg)

        condition = pick_condition(bundle)
        medication = pick_medication_request(bundle)
        encounters = resources_of_type(bundle, "Encounter")
        encounter = encounters[0] if encounters else None

        ccda_xml = build_ccda(
            identity,
            condition,
            medication,
            encounter,
            ssn_present=identity.get("ssn_present_in_ccda", True),
        )
        with open(os.path.join(CCDA_DOCS_DIR, f"{base_name}.xml"), "w", encoding="utf-8") as fh:
            fh.write(ccda_xml)

        if identity.get("medication_status_override") and medication is not None:
            med_control_id = f"{base_name}-rds"
            rds_msg = build_rds_o13(identity, medication, control_id=med_control_id)
            with open(os.path.join(HL7V2_FEEDS_DIR, f"{base_name}_rds_o13.hl7"), "w", encoding="utf-8", newline="\r") as fh:
                fh.write(rds_msg)

        manifest_lines.append(f"## {base_name}")
        manifest_lines.append(f"- Source bundle: `data/synthea_raw/fhir/{filename}`")
        manifest_lines.append(f"- Discrepancy profile: {DISCREPANCY_NOTES[index]}")
        manifest_lines.append("")

    manifest_path = os.path.join(os.path.dirname(HL7V2_FEEDS_DIR), "..", "docs", "fixture_discrepancies.md")
    manifest_path = os.path.normpath(manifest_path)
    with open(manifest_path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(manifest_lines) + "\n")

    print(f"Generated fixtures for {len(patients)} patients.")
    print(f"Manifest written to {manifest_path}")


if __name__ == "__main__":
    main()
