#!/usr/bin/env bash
# Exercise the shipped helpers with an isolated stage and synthetic values only.
set -euo pipefail
cd "$(dirname "$0")/.."
tmp=$(mktemp -d)
trap 'rm -f "$tmp"/{stage.sh,saved,original,output}; rmdir "$tmp"' EXIT
export ENV_FILE="$tmp/saved"
template=skills/engineering/wizard/template.sh
grep -q '^# STAGES:' "$template" || exit 1
sed '/^# STAGES:/,$d' "$template" > "$tmp/stage.sh"
cat >> "$tmp/stage.sh" <<'STAGE'
"$1" EXAMPLE "Enter value"
write_env EXAMPLE "$EXAMPLE"
STAGE

fail() { echo "$mode failed: $1" >&2; exit 1; }
for mode in ask ask_secret; do
  saved='EXAMPLE="demo$SUFFIX"'
  for ending in LF CRLF; do
    if [[ $ending == CRLF ]]; then
      printf '%s\r\n' "$saved" > "$ENV_FILE"
    else
      printf '%s\n' "$saved" > "$ENV_FILE"
    fi
    cp "$ENV_FILE" "$tmp/original"
    if printf '\n' | bash "$tmp/stage.sh" "$mode" > "$tmp/output" 2>&1; then
      fail "accepted blank input for undecodable value ($ending)"
    fi
    cmp -s "$ENV_FILE" "$tmp/original" || fail "changed file on EOF ($ending)"
  done
  printf '\n\nreplacement\n' | bash "$tmp/stage.sh" "$mode" > "$tmp/output" 2>&1
  [[ $(cat "$ENV_FILE") == "EXAMPLE='replacement'" ]] || fail "did not retry"
  if grep -Eq 'demo|replacement' "$tmp/output"; then fail "printed a value"; fi
  printf '\n' | bash "$tmp/stage.sh" "$mode" > "$tmp/output"
  [[ $(cat "$ENV_FILE") == "EXAMPLE='replacement'" ]] || fail "lost readable default"
  : > "$ENV_FILE"
  printf '\n' | bash "$tmp/stage.sh" "$mode" > "$tmp/output"
  [[ $(cat "$ENV_FILE") == "EXAMPLE=''" ]] || fail "changed missing-key behavior"
  echo "$mode passed"
done
