#!/usr/bin/env bash
# Download the pinned Synthea release jar (see src/common/config.py for the
# exact version/commit/URL). Not committed to git -- it's a 200MB build
# artifact, trivially re-downloadable and reproducible via the pinned URL.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

read -r JAR_URL EXPECTED_SIZE <<< "$(python3 -c '
import sys
sys.path.insert(0, "src")
from common.config import SYNTHEA_JAR_URL, SYNTHEA_JAR_SIZE_BYTES
print(SYNTHEA_JAR_URL, SYNTHEA_JAR_SIZE_BYTES)
')"

DEST_DIR=".synthea_bin"
DEST="$DEST_DIR/synthea-with-dependencies.jar"
mkdir -p "$DEST_DIR"

if [ -f "$DEST" ] && [ "$(stat -c%s "$DEST" 2>/dev/null || stat -f%z "$DEST")" = "$EXPECTED_SIZE" ]; then
  echo "Synthea jar already present at $DEST (size matches pinned release)"
  exit 0
fi

echo "Downloading pinned Synthea jar from $JAR_URL"
curl -sL -o "$DEST" "$JAR_URL"

ACTUAL_SIZE="$(stat -c%s "$DEST" 2>/dev/null || stat -f%z "$DEST")"
if [ "$ACTUAL_SIZE" != "$EXPECTED_SIZE" ]; then
  echo "Downloaded jar size ($ACTUAL_SIZE) does not match expected pinned size ($EXPECTED_SIZE)" >&2
  exit 1
fi

echo "Synthea jar downloaded and verified: $DEST"
