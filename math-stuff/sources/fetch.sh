#!/usr/bin/env bash
# Re-fetch the third-party papers this repo's notes refer to, and regenerate the text extractions.
# Requires curl and pdftotext (poppler-utils).
set -euo pipefail
cd "$(dirname "$0")"
B=https://raw.githubusercontent.com/google-research/google-research/master/cogentic_research_papers
for d in integer_factorization deterministic_factoring_l34 discrete_logarithm; do
  mkdir -p "$d"; curl -sfL -o "$d/paper.pdf" "$B/$d/paper.pdf"
  curl -sfL -o "$d/README.md"  "$B/$d/README.md" || true
  pdftotext -layout "$d/paper.pdf" "$d/paper.txt"
done
mkdir -p cogentic_framework arxiv_2610.28338
curl -sfL -o cogentic_framework/paper.pdf https://arxiv.org/pdf/2609.40324
pdftotext -layout cogentic_framework/paper.pdf cogentic_framework/paper.txt
curl -sfL -o arxiv_2610.28338/paper.pdf   https://arxiv.org/pdf/2610.28338
echo "done; extractions regenerated"
