#!/usr/bin/env bash
# Scrub machine-identifying strings from tracked files. Agent outputs embed absolute job-folder paths
# (file:///home/<user>/claude-scratch/gemini-work/agyjob_*/inputs/...), so this needs re-running before
# any publish. Run from the repo root; safe to run repeatedly.
set -euo pipefail
cd "$(dirname "$0")/.."
HOST="${SCRUB_HOST:-$(hostname -s)}"   # machine name is read, never hardcoded
files=$(git grep -lE "file:///home/|/home/[a-z]+/claude-scratch|$HOST" HEAD 2>/dev/null | sed 's|^HEAD:||' || true)
[ -z "$files" ] && { echo "nothing to scrub"; exit 0; }
for f in $files; do
  [ -f "$f" ] || continue
  sed -i -E \
    -e 's|file:///home/[A-Za-z0-9_.-]+/claude-scratch/gemini-work/agyjob_[A-Za-z0-9]+/inputs/|staged://|g' \
    -e 's|/home/[A-Za-z0-9_.-]+/claude-scratch/factoring-in-p|$REPO|g' \
    -e 's|/home/[A-Za-z0-9_.-]+/claude-scratch|$WORK|g' \
    -e 's|/home/[A-Za-z0-9_.-]+|$HOME|g' \
    -e "s|$HOST|the-workstation|g" "$f"
  echo "  scrubbed $f"
done
echo "re-check: $(git grep -lE "file:///home/|/home/[a-z]+/claude-scratch|$HOST" 2>/dev/null | wc -l) files still match"
