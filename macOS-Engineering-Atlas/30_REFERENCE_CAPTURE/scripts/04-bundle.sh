#!/usr/bin/env bash
# Bundles a capture directory with SHA-256 digests for transport.
# Usage: ./04-bundle.sh <capture-dir> [output.tar.gz]
set -euo pipefail

DIR="${1:?usage: 04-bundle.sh <capture-dir> [output.tar.gz]}"
OUT="${2:-$(basename "$DIR").tar.gz}"

[ -d "$DIR" ] || { echo "no such directory: $DIR" >&2; exit 1; }

( cd "$DIR" && sha256sum -- * > SHA256SUMS.tar )
tar -czf "$OUT" -C "$DIR" .
sha256sum "$OUT" > "$OUT.sha256"
echo "wrote $OUT ($(wc -c < "$OUT") bytes) and $OUT.sha256"
sha256sum -c "$OUT.sha256"