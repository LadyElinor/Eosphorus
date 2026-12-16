#!/usr/bin/env bash
# Optional reproduction. Downloads and executes the listed public source
# revisions in a temporary directory. Use a disposable runner without secrets.
set -euo pipefail
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
cd "$work"
checkout_source() {
  local repo="$1" revision="$2"
  git init -q "$repo"
  git -C "$repo" fetch -q --depth=1 "https://github.com/LadyElinor/$repo.git" "$revision"
  git -C "$repo" checkout -q --detach FETCH_HEAD
  test "$(git -C "$repo" rev-parse HEAD)" = "$revision"
  echo "$repo $revision"
}
checkout_source AcccountableCare 3fd76c4db12ebb48817fe58a17912d97be64e27d
checkout_source unfinished-commonwealth 84c46cca1c34f7fe6ba9d3df2981c86d7bb465d1
checkout_source BAB4L0N 4160026289d7c320325e29cb3cd8d373a0c51872
checkout_source GeometricReasoner 67c5a7c32acedb708e578b62ca008ab54d75cb86
cd AcccountableCare
unset LEAN_PATH
python3 --version
lean --version
export PYTHONNOUSERSITE=1
export PYTHONPATH="$work/GeometricReasoner:$work/unfinished-commonwealth:$work/BAB4L0N"
python3 bridges/check_opportunity.py
