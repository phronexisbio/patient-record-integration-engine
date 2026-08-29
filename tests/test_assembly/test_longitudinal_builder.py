"""Phase 4: longitudinal_builder.py -- clustering identity_resolution's
match decisions into resolved patients, and merging each cluster's
per-source identity into one canonical record."""

import os

import pytest
import requests

from assembly.longitudinal_builder import cluster_identities, merge_patient_identities
from common.config import CCDA_DOCS_DIR, FHIR_BASE_URL, HL7V2_FEEDS_DIR
from common.models import PatientIdentity, SourceRef
from identity_resolution.confidence_scoring import ConfidenceTier, MatchDecision
from identity_resolution.match_registry import ResolvedMatch, resolve_matches
from ingestion.ccda_parser import parse_ccda_file
from ingestion.fhir_client import FHIRSourceClient, seed_fixture_patients
from ingestion.hl7v2_parser import parse_hl7v2_file


def _identity(source_type, ref, family="Doe", mrn=None):
    return PatientIdentity(
        source=SourceRef(source_type=source_type, source_file_ref=ref),
        mrn=mrn, ssn=None, family_name=family, given_names=["Jane"],
        gender_raw="F", birth_date_raw="1990-01-01",
    )


def _match(identity_a, identity_b, tier):
    return ResolvedMatch(
        identity_a=identity_a,
        identity_b=identity_b,
        decision=MatchDecision(tier=tier, score=1.0 if tier == ConfidenceTier.EXACT else 0.5, method="deterministic", matched_fields=["mrn"]),
    )


class TestClusterIdentities:
    def test_transitive_matches_form_one_cluster(self):
        a = _identity("hl7v2", "a")
        b = _identity("ccda", "b")
        c = _identity("fhir", "c")
        matches = [
            _match(a, b, ConfidenceTier.EXACT),
            _match(b, c, ConfidenceTier.EXACT),
        ]
        clusters = cluster_identities(matches)
        assert len(clusters) == 1
        assert len(clusters[0]) == 3

    def test_no_match_pairs_stay_in_separate_clusters(self):
        a = _identity("hl7v2", "a")
        b = _identity("ccda", "b")
        matches = [_match(a, b, ConfidenceTier.NO_MATCH)]
        clusters = cluster_identities(matches)
        assert len(clusters) == 2

    def test_clustering_is_deterministic_regardless_of_input_order(self):
        a = _identity("hl7v2", "a")
        b = _identity("ccda", "b")
        c = _identity("fhir", "c")
        matches_forward = [_match(a, b, ConfidenceTier.EXACT), _match(b, c, ConfidenceTier.EXACT)]
        matches_reversed = [_match(b, c, ConfidenceTier.EXACT), _match(a, b, ConfidenceTier.EXACT)]

        clusters_1 = cluster_identities(matches_forward)
        clusters_2 = cluster_identities(matches_reversed)

        keys_1 = [[i.source.source_file_ref for i in cluster] for cluster in clusters_1]
        keys_2 = [[i.source.source_file_ref for i in cluster] for cluster in clusters_2]
        assert keys_1 == keys_2


class TestMergePatientIdentities:
    def test_highest_priority_source_wins_when_all_populated(self):
        fhir_identity = _identity("fhir", "a", family="FromFHIR")
        ccda_identity = _identity("ccda", "b", family="FromCCDA")

        merged, log = merge_patient_identities([ccda_identity, fhir_identity])

        assert merged.family_name == "FromFHIR"
        assert merged.source.source_type == "fhir"

    def test_missing_field_falls_back_to_next_priority_source_and_logs_it(self):
        fhir_identity = _identity("fhir", "a")
        fhir_identity.ssn = None  # highest-priority source lacks SSN
        ccda_identity = _identity("ccda", "b")
        ccda_identity.ssn = "999-11-2222"

        merged, log = merge_patient_identities([fhir_identity, ccda_identity])

        assert merged.ssn == "999-11-2222"
        fallback_entries = [e for e in log if e.field == "ssn"]
        assert len(fallback_entries) == 1
        assert fallback_entries[0].source_type == "ccda"
        assert fallback_entries[0].rule_applied == "merge:filled_from_ccda_(primary_source_had_no_value)"
        assert fallback_entries[0].confidence == 1.0

    def test_no_log_entry_when_primary_source_already_has_the_field(self):
        fhir_identity = _identity("fhir", "a")
        ccda_identity = _identity("ccda", "b")

        merged, log = merge_patient_identities([fhir_identity, ccda_identity])

        assert log == []  # fhir (primary) had every field, no fallback needed


def _server_reachable() -> bool:
    try:
        return requests.get(f"{FHIR_BASE_URL}/metadata", timeout=3).status_code == 200
    except requests.exceptions.RequestException:
        return False


@pytest.mark.skipif(not _server_reachable(), reason="HAPI FHIR server not reachable (run scripts/bootstrap.sh)")
def test_real_fixture_cohort_clusters_into_exactly_five_patients_of_three_sources_each():
    fhir_client = FHIRSourceClient()
    patient_ids = seed_fixture_patients(fhir_client)

    identities = []
    for base_name, fhir_id in patient_ids.items():
        identities.append(fhir_client.fetch_patient_record(fhir_id).identity)
        identities.append(parse_ccda_file(os.path.join(CCDA_DOCS_DIR, f"{base_name}.xml")).identity)
        identities.append(parse_hl7v2_file(os.path.join(HL7V2_FEEDS_DIR, f"{base_name}_adt_a01.hl7")).identity)

    resolved = resolve_matches(identities)
    clusters = cluster_identities(resolved)

    assert len(clusters) == 5
    for cluster in clusters:
        assert len(cluster) == 3
        source_types = {i.source.source_type for i in cluster}
        assert source_types == {"fhir", "ccda", "hl7v2"}

        merged, _ = merge_patient_identities(cluster)
        assert merged.mrn
        assert merged.family_name
