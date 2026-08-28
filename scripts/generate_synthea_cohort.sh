#!/usr/bin/env bash
# The single source of truth for the exact Synthea invocation used to
# produce data/synthea_raw/. Every flag here affects reproducibility
# (Section 0b) -- in particular -r pins the simulation's reference date,
# without which two runs with the identical seed produce different output
# depending on wall-clock time at generation.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

SYNTHEA_JAR="${SYNTHEA_JAR:-.synthea_bin/synthea-with-dependencies.jar}"
if [ ! -f "$SYNTHEA_JAR" ]; then
  scripts/fetch_synthea.sh
fi

read -r SEED_VAL POP_VAL STATE_VAL REF_DATE <<< "$(python3 -c '
import sys
sys.path.insert(0, "src")
from common.config import RANDOM_SEED, SYNTHEA_POPULATION_SIZE, SYNTHEA_STATE, SYNTHEA_REFERENCE_DATE
print(RANDOM_SEED, SYNTHEA_POPULATION_SIZE, SYNTHEA_STATE, SYNTHEA_REFERENCE_DATE)
')"

rm -rf data/synthea_raw
java -jar "$SYNTHEA_JAR" \
  -s "$SEED_VAL" -cs "$SEED_VAL" -p "$POP_VAL" -r "$REF_DATE" \
  --exporter.baseDirectory="data/synthea_raw/" \
  --exporter.fhir.export=true \
  --exporter.fhir.excluded_resources="ExplanationOfBenefit,Claim,DocumentReference" \
  --exporter.hospital.fhir.export=true \
  --exporter.practitioner.fhir.export=true \
  --exporter.csv.export=false \
  --exporter.years_of_history=5 \
  "$STATE_VAL"

# Synthea names the metadata/practitionerInformation/hospitalInformation
# files with a run-timestamp -- deterministic content, non-deterministic
# filename. Normalize to fixed names so the committed fixture set (and any
# regeneration of it) is byte-for-byte comparable across runs.
mv data/synthea_raw/fhir/practitionerInformation*.json data/synthea_raw/fhir/practitionerInformation.json
mv data/synthea_raw/fhir/hospitalInformation*.json data/synthea_raw/fhir/hospitalInformation.json
mv data/synthea_raw/metadata/*.json data/synthea_raw/metadata/generation_run.json
rmdir data/synthea_raw/x12 2>/dev/null || true

echo "Synthetic cohort generated at data/synthea_raw/"
