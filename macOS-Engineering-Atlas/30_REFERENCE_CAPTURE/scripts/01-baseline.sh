#!/usr/bin/env bash
# Read-only baseline inventory for the macOS Engineering Atlas reference capture.
# Writes nothing outside ./capture-<timestamp>/. Never changes settings.
#
# Digests use `shasum -a 256`, which exists on every macOS release; `sha256sum`
# only ships with macOS 15 and later.
set -euo pipefail

OUT="capture-$(date +%Y%m%dT%H%M%S)"
mkdir -p "$OUT"

{
  echo "# reference baseline / $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "## sw_vers";                 sw_vers
  echo "## uname";                   uname -a
  echo "## hw.model";                sysctl -n hw.model 2>/dev/null || echo "unavailable"
  echo "## kern.hv_vmm_present (1 under a hypervisor, 0 on bare metal)"; sysctl -n kern.hv_vmm_present 2>/dev/null || echo "unavailable"
  echo "## machdep.cpu.brand_string"; sysctl -n machdep.cpu.brand_string 2>/dev/null || echo "unavailable"
  echo "## SIP status (read-only)";  csrutil status 2>/dev/null || echo "csrutil unavailable (requires Recovery on some releases)"
  echo "## Gatekeeper assessment policy (read-only)"; spctl --status 2>/dev/null || echo "spctl unavailable"
  echo "## FileVault state (read-only)"; fdesetup status 2>/dev/null || echo "fdesetup unavailable"
  echo "## power assertions";         pmset -g assertions 2>/dev/null | head -20
  echo "## displays (read-only)";     system_profiler SPDisplaysDataType 2>/dev/null | sed -n '1,60p'
  echo "## audio hardware (read-only)"; system_profiler SPAudioDataType 2>/dev/null | sed -n '1,40p'
  echo "## storage (read-only)";      system_profiler SPStorageDataType 2>/dev/null | sed -n '1,40p'
  echo "## redaction notice"
  echo "hostname, device names and account identifiers appear above. Remove or"
  echo "replace them before this bundle is attached as public evidence; the"
  echo "digests are regenerated after redaction and the original is kept private."
} > "$OUT/baseline.txt" 2>&1

# Bundled default domains. `defaults read` is read-only; domains that do not
# exist are recorded as absent, not treated as an error.
{
  for domain in \
    NSGlobalDomain \
    com.apple.dock \
    com.apple.finder \
    com.apple.symbolichotkeys \
    com.apple.universalaccess \
    com.apple.screensaver \
    com.apple.preference.general; do
    echo "## $domain"
    defaults read "$domain" 2>&1 | sed -n '1,80p' || true
  done
} > "$OUT/defaults-domains.txt" 2>&1

if [ -n "$(ls -A "$OUT")" ]; then
  ( cd "$OUT" && find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 shasum -a 256 > SHA256SUMS )
else
  echo "no capture files were produced" >&2
  exit 1
fi
echo "wrote $OUT ($(wc -l < "$OUT/SHA256SUMS") digested files)"