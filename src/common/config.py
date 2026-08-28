"""Central, single-source-of-truth configuration for reproducibility.

Every fixed random seed, pinned external version, and default connection
setting used anywhere in the pipeline is defined here and imported from
here — never redefined or re-seeded ad hoc in another module. See
docs/BUILD_PLAN.md Section 0b ("Reproducibility Requirements").
"""

from __future__ import annotations

import os

# ---------------------------------------------------------------------------
# Fixed randomness (Section 0b: "Fix all randomness")
# ---------------------------------------------------------------------------
# Used to seed: Synthea's patient generator, and any probabilistic
# identity-matching step (recordlinkage comparison/classification). Do not
# call random.random(), numpy.random, or a library's unseeded default
# anywhere else in this codebase — import RANDOM_SEED from here instead.
RANDOM_SEED: int = 20260101

# ---------------------------------------------------------------------------
# Pinned external tool/image/dataset versions (Section 0b: "Pin everything")
# ---------------------------------------------------------------------------
SYNTHEA_VERSION: str = "v4.0.0"
SYNTHEA_COMMIT: str = "0185c09ea9d10a822c6f5f3ef9bdcbcbe960c813"
SYNTHEA_JAR_URL: str = (
    "https://github.com/synthetichealth/synthea/releases/download/"
    f"{SYNTHEA_VERSION}/synthea-with-dependencies.jar"
)
SYNTHEA_JAR_SIZE_BYTES: int = 201164144  # verified against the GitHub release asset

HAPI_FHIR_IMAGE: str = "hapiproject/hapi:v8.10.0-3"
POSTGRES_IMAGE: str = "postgres:16.15-alpine3.24"

# ---------------------------------------------------------------------------
# Synthetic cohort generation parameters (Phase 0)
# ---------------------------------------------------------------------------
SYNTHEA_POPULATION_SIZE: int = 40  # within the plan's target 25-50 patients
SYNTHEA_STATE: str = "Massachusetts"
# Synthea anchors simulated ages/encounter dates to "now" unless given an
# explicit reference date -- without this, two runs with the identical
# seed produce different output depending on wall-clock time at
# generation, which would silently violate Section 0b's determinism
# requirement. Fixed once, referenced everywhere Synthea is invoked.
SYNTHEA_REFERENCE_DATE: str = "20260828"

# ---------------------------------------------------------------------------
# Connection defaults (overridable via environment for CI / docker-compose)
# ---------------------------------------------------------------------------
FHIR_BASE_URL: str = os.environ.get("FHIR_BASE_URL", "http://localhost:8888/fhir")

POSTGRES_HOST: str = os.environ.get("POSTGRES_HOST", "localhost")
POSTGRES_PORT: int = int(os.environ.get("POSTGRES_PORT", "55432"))
POSTGRES_DB: str = os.environ.get("POSTGRES_DB", "patient_record")
POSTGRES_USER: str = os.environ.get("POSTGRES_USER", "patient_record")
POSTGRES_PASSWORD: str = os.environ.get("POSTGRES_PASSWORD", "patient_record")


def postgres_dsn() -> str:
    return (
        f"postgresql+psycopg2://{POSTGRES_USER}:{POSTGRES_PASSWORD}"
        f"@{POSTGRES_HOST}:{POSTGRES_PORT}/{POSTGRES_DB}"
    )


# ---------------------------------------------------------------------------
# Repository paths
# ---------------------------------------------------------------------------
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DATA_DIR = os.path.join(REPO_ROOT, "data")
SYNTHEA_RAW_DIR = os.path.join(DATA_DIR, "synthea_raw")
HL7V2_FEEDS_DIR = os.path.join(DATA_DIR, "hl7v2_feeds")
CCDA_DOCS_DIR = os.path.join(DATA_DIR, "ccda_docs")
DOCS_DIR = os.path.join(REPO_ROOT, "docs")
