#!/usr/bin/env python3
import json,argparse
from pathlib import Path
def score(path):
    rows=[json.loads(x) for x in Path(path).read_text().splitlines() if x.strip()]; n=len(rows)
    v=sum(r["prediction"] is not None for r in rows)
    e=sum(r["prediction"]==r["expected"] for r in rows if r["prediction"] is not None)
    c=sum(r["prediction"] is not None and r["prediction"].get("needs_clarification")==r["expected"]["needs_clarification"] for r in rows)
    return n,v/n,e/n,c/n
p=argparse.ArgumentParser()
for x in ["base","adapter-a","adapter-b"]:p.add_argument("--"+x,required=True)
a=p.parse_args(); rows=[("Base",score(a.base)),("Adapter A",score(a.adapter_a)),("Adapter B",score(a.adapter_b))]
s=["# VoxQuery STT refinement comparison","","| Model | Rows | Valid JSON | Exact match | Clarification accuracy |","|---|---:|---:|---:|---:|"]
for name,m in rows:s.append(f"| {name} | {m[0]} | {m[1]:.3f} | {m[2]:.3f} | {m[3]:.3f} |")
out=Path(__file__).resolve().parents[1]/"runs/comparison.md";out.write_text("\n".join(s)+"\n");print(out.read_text())
