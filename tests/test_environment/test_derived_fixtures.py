"""Phase 0: the derived HL7v2/CCDA fixtures (data/hl7v2_feeds,
data/ccda_docs) are structurally valid and deliberately discrepant
relative to their source FHIR bundle, per docs/BUILD_PLAN.md Phase 0's
last bullet ("deliberately introducing realistic discrepancies")."""

import os

import pytest
from hl7apy.parser import parse_message
from lxml import etree

from common.config import HL7V2_FEEDS_DIR, CCDA_DOCS_DIR

pytestmark = pytest.mark.skipif(
    not os.path.isdir(HL7V2_FEEDS_DIR) or not os.listdir(HL7V2_FEEDS_DIR),
    reason="derived fixtures not generated (run scripts/generate_fixtures.py)",
)


def _hl7_files():
    return sorted(f for f in os.listdir(HL7V2_FEEDS_DIR) if f.endswith(".hl7"))


def _ccda_files():
    return sorted(f for f in os.listdir(CCDA_DOCS_DIR) if f.endswith(".xml"))


def test_every_hl7v2_message_parses_and_uses_cr_segment_terminator():
    for filename in _hl7_files():
        path = os.path.join(HL7V2_FEEDS_DIR, filename)
        # newline='' preserves the raw \r segment terminator -- HL7v2's
        # wire format, not a text-mode line ending -- so it must not be
        # translated by Python's universal-newlines handling.
        with open(path, encoding="utf-8", newline="") as fh:
            content = fh.read()
        assert "\r" in content
        msg = parse_message(content, find_groups=True)
        assert msg.name

def test_every_ccda_document_is_well_formed_xml_with_required_sections():
    ns = {"v3": "urn:hl7-org:v3"}
    for filename in _ccda_files():
        tree = etree.parse(os.path.join(CCDA_DOCS_DIR, filename))
        root = tree.getroot()
        assert root.tag == "{urn:hl7-org:v3}ClinicalDocument"
        assert root.find("v3:recordTarget/v3:patientRole", ns) is not None
        sections = root.findall(".//v3:section", ns)
        assert len(sections) >= 3  # problems, medications, encounters at minimum


def test_derived_fixtures_cover_the_five_documented_discrepancy_profiles():
    manifest_path = os.path.join(os.path.dirname(HL7V2_FEEDS_DIR), "..", "docs", "fixture_discrepancies.md")
    manifest_path = os.path.normpath(manifest_path)
    assert os.path.isfile(manifest_path)
    with open(manifest_path, encoding="utf-8") as fh:
        content = fh.read()
    assert content.count("Discrepancy profile:") == 5


def test_at_least_one_patient_has_ssn_present_in_one_source_and_absent_in_another():
    """Sanity check for the 'missing SSN in one source' discrepancy the
    plan requires -- at least one HL7v2/CCDA pair must disagree on SSN
    presence."""
    for filename in _hl7_files():
        if not filename.endswith("_adt_a01.hl7"):
            continue
        base = filename[: -len("_adt_a01.hl7")]
        hl7_path = os.path.join(HL7V2_FEEDS_DIR, filename)
        ccda_path = os.path.join(CCDA_DOCS_DIR, f"{base}.xml")
        if not os.path.isfile(ccda_path):
            continue
        with open(hl7_path, encoding="utf-8", newline="") as fh:
            hl7_content = fh.read()
        with open(ccda_path, encoding="utf-8") as fh:
            ccda_content = fh.read()
        hl7_has_ssn = bool(parse_message(hl7_content, find_groups=True).pid.pid_19.value)
        ccda_has_ssn = "2.16.840.1.113883.4.1" in ccda_content
        if hl7_has_ssn != ccda_has_ssn:
            return
    pytest.fail("expected at least one patient with SSN present in exactly one source")
