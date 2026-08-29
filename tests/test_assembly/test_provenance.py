"""Phase 4: provenance.py -- source_file_ref tagging, Provenance
resource construction, and the HAPI FHIR upsert/write mechanism.

Requires the Docker stack (HAPI FHIR) to be up -- skipped otherwise.
"""

import pytest
import requests
from fhir.resources.R4B.codeableconcept import CodeableConcept
from fhir.resources.R4B.coding import Coding
from fhir.resources.R4B.condition import Condition
from fhir.resources.R4B.patient import Patient
from fhir.resources.R4B.reference import Reference

from assembly.provenance import (
    SOURCE_FILE_REF_IDENTIFIER_SYSTEM,
    HAPIFHIRWriter,
    build_provenance,
    tag_with_identifier,
    tag_with_source_identifier,
)
from common.config import FHIR_BASE_URL
from common.models import SourceRef


def _server_reachable() -> bool:
    try:
        return requests.get(f"{FHIR_BASE_URL}/metadata", timeout=3).status_code == 200
    except requests.exceptions.RequestException:
        return False


pytestmark = pytest.mark.skipif(not _server_reachable(), reason="HAPI FHIR server not reachable (run scripts/bootstrap.sh)")


def _condition() -> Condition:
    # A display-only subject (no `.reference`) avoids HAPI's referential
    # integrity check, which requires any Patient/<id> reference to
    # resolve to a real, already-created Patient.
    return Condition(
        subject=Reference(display="Test Patient (no server-side reference)"),
        code=CodeableConcept(coding=[Coding(system="http://snomed.info/sct", code="123", display="test")]),
    )


def test_tag_with_source_identifier_adds_the_identifier():
    condition = _condition()
    source = SourceRef(source_type="ccda", source_file_ref="data/ccda_docs/x.xml#Condition[0]")
    tag_with_source_identifier(condition, source)

    assert len(condition.identifier) == 1
    assert condition.identifier[0].system == SOURCE_FILE_REF_IDENTIFIER_SYSTEM
    assert condition.identifier[0].value == source.source_file_ref


def test_tag_with_identifier_is_idempotent_not_additive():
    condition = _condition()
    tag_with_identifier(condition, "urn:test", "value-1")
    tag_with_identifier(condition, "urn:test", "value-1")

    assert len(condition.identifier) == 1


def test_build_provenance_records_target_agent_and_entity():
    source = SourceRef(source_type="hl7v2", source_file_ref="data/hl7v2_feeds/x.hl7", message_or_document_id="msg-1")
    provenance = build_provenance("Condition", "42", source)

    assert provenance.target[0].reference == "Condition/42"
    assert provenance.agent[0].who.display == "hl7v2"
    assert provenance.entity[0].what.identifier.value == source.source_file_ref
    assert "msg-1" in provenance.entity[0].what.display


class TestHAPIFHIRWriter:
    def test_upsert_by_identifier_creates_then_reuses_the_same_id(self):
        writer = HAPIFHIRWriter(FHIR_BASE_URL)
        patient = Patient(gender="unknown")

        first_id = writer.upsert_by_identifier(patient, "urn:test:provenance-writer", "patient-upsert-1")
        second_id = writer.upsert_by_identifier(Patient(gender="unknown"), "urn:test:provenance-writer", "patient-upsert-1")

        assert first_id == second_id

    def test_upsert_by_identifier_rejects_a_value_with_reserved_url_characters_correctly(self):
        """Regression: the identifier value here contains '#' and '/',
        which previously got mis-parsed as a URL fragment when
        hand-interpolated into the request URL, silently truncating the
        query and causing a 400 from HAPI."""
        writer = HAPIFHIRWriter(FHIR_BASE_URL)
        value = "data/ccda_docs/x.xml#Condition[0]"

        first_id = writer.upsert_by_identifier(_condition(), "urn:test:provenance-writer", value)
        second_id = writer.upsert_by_identifier(_condition(), "urn:test:provenance-writer", value)

        assert first_id == second_id

    def test_write_with_provenance_upserts_resource_and_creates_fresh_provenance_each_call(self):
        writer = HAPIFHIRWriter(FHIR_BASE_URL)
        source = SourceRef(source_type="ccda", source_file_ref="data/ccda_docs/write-with-provenance-test.xml")

        resource_id_1, provenance_id_1 = writer.write_with_provenance(_condition(), source)
        resource_id_2, provenance_id_2 = writer.write_with_provenance(_condition(), source)

        assert resource_id_1 == resource_id_2  # the clinical resource is upserted, not duplicated
        assert provenance_id_1 != provenance_id_2  # each write is its own provenance record

        provenance_response = requests.get(f"{FHIR_BASE_URL}/Provenance/{provenance_id_1}")
        assert provenance_response.status_code == 200
        assert provenance_response.json()["target"][0]["reference"] == f"Condition/{resource_id_1}"
