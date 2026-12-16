#!/usr/bin/env bash
# Build the local modules from source. Never resolve against stale object files.
set -euo pipefail
cd "$(dirname "$0")"
build="$(mktemp -d)"
trap 'rm -rf "$build"' EXIT
export LEAN_PATH="$build"
lean --version
for name in Eosphorus Continuity Ride Power Depot Care CareCases Selection SelectionCases Warrants WarrantCases Correction CorrectionCases; do
  lean -DwarningAsError=true -o "$build/$name.olean" "$name.lean" | tee "$build/$name.log"
  if grep -w sorryAx "$build/$name.log"; then exit 1; fi
done
bash ../integration/check_bridge.sh
