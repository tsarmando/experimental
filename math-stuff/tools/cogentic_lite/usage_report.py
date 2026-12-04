#!/usr/bin/env python3
"""Report real agy token usage recorded by run_round.agy (runs/usage.jsonl)."""
import json, sys
from collections import defaultdict
from pathlib import Path
f = Path(__file__).resolve().parents[2] / "runs" / "usage.jsonl"
if not f.exists():
    sys.exit("no usage recorded yet (runs/usage.jsonl); it fills as new calls succeed")
agg = defaultdict(lambda: defaultdict(int))
for ln in f.read_text().splitlines():
    try: d = json.loads(ln)
    except Exception: continue
    a = agg[d.get("model", "?")]
    a["calls"] += 1
    for k in ("input_tokens", "output_tokens", "thinking_tokens", "cache_read_tokens", "total_tokens"):
        a[k] += d.get(k) or 0
print(f"{'model':28} {'calls':>5} {'in':>10} {'out':>9} {'think':>9} {'cached':>9} {'total':>10}")
tot = defaultdict(int)
for m, a in sorted(agg.items()):
    print(f"{m:28} {a['calls']:5} {a['input_tokens']:10} {a['output_tokens']:9} "
          f"{a['thinking_tokens']:9} {a['cache_read_tokens']:9} {a['total_tokens']:10}")
    for k, v in a.items(): tot[k] += v
print(f"{'TOTAL':28} {tot['calls']:5} {tot['input_tokens']:10} {tot['output_tokens']:9} "
      f"{tot['thinking_tokens']:9} {tot['cache_read_tokens']:9} {tot['total_tokens']:10}")
