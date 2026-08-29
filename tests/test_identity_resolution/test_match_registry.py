"""Phase 2: match_registry.py -- persists every match (including
NO_MATCH) to Postgres with source references, confidence, and timestamp;
orchestrates deterministic -> probabilistic resolution across real
ingested identities from all three sources.

Requires Postgres from docker-compose.yml to be up -- skipped otherwise,
consistent with the Phase 0/1 pattern for tests needing the Docker stack.
"""

import os

import pytest
from sqlalchemy import text
from sqlalchemy.exc import OperationalError

from common.config import CCDA_DOCS_DIR, HL7V2_FEEDS_DIR
from identity_resolution.match_registry import (
    get_engine,
    init_schema,
    resolve_and_persist_matches,
    resolve_matches,
)
from ingestion.ccda_parser import parse_ccda_file
from ingestion.fhir_client import FHIRSourceClient, seed_fixture_patients
from ingestion.hl7v2_parser import parse_hl7v2_file


def _postgres_reachable() -> bool:
    try:
        engine = get_engine()
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return True
    except OperationalError:
        return False


pytestmark = pytest.mark.skipif(not _postgres_reachable(), reason="Postgres not reachable (run scripts/bootstrap.sh)")


@pytest.fixture()
def engine():
    engine = get_engine()
    init_schema(engine)
    with engine.begin() as conn:
        conn.execute(text("DELETE FROM patient_matches"))
    yield engine


@pytest.fixture(scope="module")
def real_identities():
    """Pulls the same 5 fixture patients from all three real ingestion
    sources (HL7v2, CCDA, FHIR) -- 15 identities, 3 per patient."""
    fhir_client = FHIRSourceClient()
    patient_ids = seed_fixture_patients(fhir_client)

    identities = []
    for base_name, fhir_id in patient_ids.items():
        identities.append(fhir_client.fetch_patient_record(fhir_id).identity)
        ccda_path = os.path.join(CCDA_DOCS_DIR, f"{base_name}.xml")
        identities.append(parse_ccda_file(ccda_path).identity)
        adt_path = os.path.join(HL7V2_FEEDS_DIR, f"{base_name}_adt_a01.hl7")
        identities.append(parse_hl7v2_file(adt_path).identity)
    return identities


def test_init_schema_creates_patient_matches_table(engine):
    with engine.connect() as conn:
        result = conn.execute(text("SELECT to_regclass('patient_matches')"))
        assert result.scalar() == "patient_matches"


def test_resolve_matches_covers_every_pair_including_no_match(real_identities):
    resolved = resolve_matches(real_identities)
    n = len(real_identities)
    expected_pairs = n * (n - 1) // 2
    assert len(resolved) == expected_pairs


def test_resolve_matches_finds_exact_match_for_every_same_patient_cross_source_pair(real_identities):
    resolved = resolve_matches(real_identities)
    exact = [r for r in resolved if r.decision.tier.value == "exact"]
    # 5 patients x 3 sources -> C(3,2)=3 same-patient pairs each = 15
    assert len(exact) == 15
    for r in exact:
        # MRN, not name, is what identifies "same real patient" here --
        # one fixture patient (Chavarría957) deliberately has a dropped
        # diacritic in its HL7v2 source (see docs/fixture_discrepancies.md),
        # so family_name is *not* a reliable same-patient signal, and MRN
        # matching correctly seeing past that is the point of this test.
        assert r.identity_a.mrn == r.identity_b.mrn
        assert "mrn" in r.decision.matched_fields


def test_resolve_matches_does_not_false_positive_across_different_real_patients(real_identities):
    resolved = resolve_matches(real_identities)
    cross_patient = [r for r in resolved if r.identity_a.mrn != r.identity_b.mrn]
    assert cross_patient  # sanity: there are cross-patient pairs to check
    assert all(r.decision.tier.value == "no_match" for r in cross_patient)


def test_persist_matches_writes_a_row_per_pair(engine, real_identities):
    resolved = resolve_and_persist_matches(engine, real_identities)
    with engine.connect() as conn:
        count = conn.execute(text("SELECT count(*) FROM patient_matches")).scalar()
    assert count == len(resolved)


def test_persisted_rows_are_ordered_deterministically(engine, real_identities):
    """Re-running resolution+persistence against the same input must
    produce rows in the same order every time (Section 0b) -- checked by
    actually re-running it, not by asserting a specific sort formula the
    test would have to reverse-engineer from match_registry.py's
    internals."""
    resolve_and_persist_matches(engine, real_identities)
    with engine.connect() as conn:
        first_run = conn.execute(
            text("SELECT source_a_ref, source_b_ref FROM patient_matches ORDER BY id")
        ).fetchall()
        conn.execute(text("DELETE FROM patient_matches"))
        conn.commit()

    resolve_and_persist_matches(engine, real_identities)
    with engine.connect() as conn:
        second_run = conn.execute(
            text("SELECT source_a_ref, source_b_ref FROM patient_matches ORDER BY id")
        ).fetchall()

    assert [tuple(r) for r in first_run] == [tuple(r) for r in second_run]


def test_persisted_exact_match_row_has_confidence_score_and_source_refs(engine, real_identities):
    resolve_and_persist_matches(engine, real_identities)
    with engine.connect() as conn:
        row = conn.execute(
            text("SELECT * FROM patient_matches WHERE confidence_tier = 'exact' LIMIT 1")
        ).mappings().first()
    assert row is not None
    assert row["confidence_score"] == 1.0
    assert row["source_a_ref"]
    assert row["source_b_ref"]
    assert row["created_at"] is not None
