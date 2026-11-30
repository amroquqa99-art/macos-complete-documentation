#!/usr/bin/env bash
# Bundles a capture directory with SHA-256 digests for transport.
# Usage: ./04-bundle.sh <capture-dir> [output.tar.gz]
#
# The archive carries exactly one authority, SHA256SUMS, which the producing
# script wrote. This helper only re-verifies it and adds the archive's own
# digest. Digests use `shasum -a 256`, which exists on every macOS release.
set -euo pipefail

DIR="${1:?usage: 04-bundle.sh <capture-dir> [output.tar.gz]}"
OUT="${2:-$(basename "$DIR").tar.gz}"

[ -d "$DIR" ] || { echo "no such directory: $DIR" >&2; exit 1; }

if [ ! -f "$DIR/SHA256SUMS" ]; then
  echo "no SHA256SUMS in $DIR; the producing script must create it" >&2
  exit 1
fi

( cd "$DIR" && shasum -a 256 -c SHA256SUMS )
tar -czf "$OUT" -C "$DIR" .
shasum -a 256 "$OUT" > "$OUT.sha256"
echo "wrote $OUT ($(wc -c < "$OUT") bytes) and $OUT.sha256"
shasum -a 256 -c "$OUT.sha256"