#!/usr/bin/env bash
# One-command bootstrap: build the pinned Docker stack, ensure the
# synthetic dataset and derived fixtures exist, run the pipeline, run the
# test suite. See docs/BUILD_PLAN.md Section 0b (Reproducibility
# Requirements) -- no manual steps, no "run these scripts in order".
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

log() { printf '\n\033[1;34m==>\033[0m %s\n' "$1"; }

# ---------------------------------------------------------------------------
# 1. Prerequisites
# ---------------------------------------------------------------------------
log "Checking prerequisites"
command -v docker >/dev/null || { echo "docker is required" >&2; exit 1; }
command -v java >/dev/null || { echo "java is required (for Synthea)" >&2; exit 1; }
if ! command -v uv >/dev/null; then
  echo "uv is required: https://docs.astral.sh/uv/getting-started/installation/" >&2
  exit 1
fi

# ---------------------------------------------------------------------------
# 2. Python environment (pinned, hash-locked via uv.lock)
# ---------------------------------------------------------------------------
log "Syncing Python environment (uv sync)"
uv sync

# ---------------------------------------------------------------------------
# 3. Docker stack (pinned image tags -- see docker-compose.yml)
# ---------------------------------------------------------------------------
log "Starting Docker stack (Postgres + HAPI FHIR)"
docker compose up -d

log "Waiting for Postgres to be healthy"
for _ in $(seq 1 30); do
  status="$(docker inspect --format='{{.State.Health.Status}}' patient_record_postgres 2>/dev/null || echo starting)"
  [ "$status" = "healthy" ] && break
  sleep 2
done
[ "$status" = "healthy" ] || { echo "Postgres did not become healthy in time" >&2; exit 1; }

log "Waiting for HAPI FHIR to accept requests"
HAPI_FHIR_PORT="${HAPI_FHIR_PORT:-8888}"
for _ in $(seq 1 60); do
  code="$(curl -s -o /dev/null -w '%{http_code}' "http://localhost:${HAPI_FHIR_PORT}/fhir/metadata" || echo 000)"
  [ "$code" = "200" ] && break
  sleep 3
done
[ "$code" = "200" ] || { echo "HAPI FHIR did not become ready in time" >&2; exit 1; }

# ---------------------------------------------------------------------------
# 4. Synthetic dataset (committed fixture set -- regenerate only if absent
#    or explicitly requested, so a normal run is byte-for-byte the
#    committed fixtures, not a fresh Synthea draw)
# ---------------------------------------------------------------------------
if [ "${REGENERATE_SYNTHEA:-0}" = "1" ] || [ ! -d data/synthea_raw/fhir ] || [ -z "$(ls -A data/synthea_raw/fhir 2>/dev/null)" ]; then
  log "Generating synthetic cohort with Synthea (pinned version, fixed seed, fixed reference date)"
  scripts/generate_synthea_cohort.sh
  log "Deriving HL7v2/CCDA fixtures from the synthetic cohort"
  uv run python scripts/generate_fixtures.py
else
  log "Using committed synthetic cohort at data/synthea_raw/ (set REGENERATE_SYNTHEA=1 to force regeneration)"
fi

# ---------------------------------------------------------------------------
# 5. Pipeline (filled in as later build-plan phases land)
# ---------------------------------------------------------------------------
if [ -f src/pipeline.py ]; then
  log "Running full pipeline"
  uv run python -m src.pipeline
else
  log "Full pipeline entrypoint (src/pipeline.py) not built yet (Phase 4/6 of docs/BUILD_PLAN.md)"
  log "Generating docs/harmonization_decisions.md (Phase 3 deliverable)"
  uv run python scripts/generate_harmonization_decisions.py
fi

# ---------------------------------------------------------------------------
# 6. Tests
# ---------------------------------------------------------------------------
log "Running test suite"
uv run pytest

log "Bootstrap complete"
