#!/usr/bin/env bash
# Section 0b's CI reproducibility check: runs the full pipeline twice
# from a clean state (fresh Docker volumes -- fresh HAPI FHIR store,
# fresh Postgres) and diffs the two runs' docs/harmonization_decisions.md
# and docs/run_manifest.json. Only their `generated_at` timestamp lines
# are expected to differ -- everything else, including every HAPI-
# assigned resource id embedded in a source_file_ref, must be identical,
# since a fresh database assigns ids deterministically in the order the
# pipeline writes them (verified empirically: see the Phase 6 commit
# this script shipped in).
#
# Run locally: ./scripts/check_reproducibility.sh
# Also run in CI: .github/workflows/reproducibility.yml
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

log() { printf '\n\033[1;34m==>\033[0m %s\n' "$1"; }

WORKDIR="$(mktemp -d)"
trap 'rm -rf "$WORKDIR"' EXIT

run_pipeline_from_clean_state() {
  local out_dir="$1"
  docker compose down -v >/dev/null 2>&1 || true
  docker compose up -d >/dev/null

  for _ in $(seq 1 40); do
    code="$(curl -s -o /dev/null -w '%{http_code}' "http://localhost:${HAPI_FHIR_PORT:-8888}/fhir/metadata" || echo 000)"
    [ "$code" = "200" ] && break
    sleep 3
  done
  [ "$code" = "200" ] || { echo "HAPI FHIR did not become ready in time" >&2; exit 1; }

  for _ in $(seq 1 30); do
    status="$(docker inspect --format='{{.State.Health.Status}}' patient_record_postgres 2>/dev/null || echo starting)"
    [ "$status" = "healthy" ] && break
    sleep 2
  done

  uv run python src/pipeline.py

  mkdir -p "$out_dir"
  cp docs/harmonization_decisions.md docs/run_manifest.json "$out_dir/"
}

log "Run 1: full pipeline from a clean state"
run_pipeline_from_clean_state "$WORKDIR/run1"

log "Run 2: full pipeline from a second clean state"
run_pipeline_from_clean_state "$WORKDIR/run2"

log "Diffing outputs (excluding each file's generated_at line/field)"

# harmonization_decisions.md: drop the one line starting "Generated ",
# which carries the run timestamp.
diff \
  <(grep -v '^Generated ' "$WORKDIR/run1/harmonization_decisions.md") \
  <(grep -v '^Generated ' "$WORKDIR/run2/harmonization_decisions.md") \
  > "$WORKDIR/harmonization_decisions.diff" || true

# run_manifest.json: drop the "generated_at" field specifically.
diff \
  <(grep -v '"generated_at"' "$WORKDIR/run1/run_manifest.json") \
  <(grep -v '"generated_at"' "$WORKDIR/run2/run_manifest.json") \
  > "$WORKDIR/run_manifest.diff" || true

failed=0

if [ -s "$WORKDIR/harmonization_decisions.diff" ]; then
  echo "REPRODUCIBILITY REGRESSION in docs/harmonization_decisions.md:" >&2
  cat "$WORKDIR/harmonization_decisions.diff" >&2
  failed=1
fi

if [ -s "$WORKDIR/run_manifest.diff" ]; then
  echo "REPRODUCIBILITY REGRESSION in docs/run_manifest.json:" >&2
  cat "$WORKDIR/run_manifest.diff" >&2
  failed=1
fi

if [ "$failed" = "1" ]; then
  echo "" >&2
  echo "Two clean-state pipeline runs produced different output beyond their timestamps." >&2
  exit 1
fi

log "Reproducibility check passed: two clean-state runs produced identical output (aside from timestamps)"
