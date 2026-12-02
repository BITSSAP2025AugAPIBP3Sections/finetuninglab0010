#!/usr/bin/env python3
import argparse,json
from pathlib import Path
from mlx_lm import load,generate
ROOT=Path(__file__).resolve().parents[1]
def parse(s):
    a=s.find("{"); b=s.rfind("}")
    if a<0 or b<a:return None
    try:return json.loads(s[a:b+1])
    except json.JSONDecodeError:return None
p=argparse.ArgumentParser()
p.add_argument("--model",default="mlx-community/Qwen3-0.6B-4bit")
p.add_argument("--adapter",default=None); p.add_argument("--split",default="valid"); p.add_argument("--output",default=None)
a=p.parse_args()
model,tok=load(a.model,adapter_path=a.adapter)
rows=[json.loads(x) for x in (ROOT/"data"/(a.split+".jsonl")).read_text().splitlines() if x.strip()]
out=Path(a.output) if a.output else ROOT/"runs"/(a.split+"-predictions.jsonl")
out.parent.mkdir(parents=True,exist_ok=True); results=[]
for r in rows:
    try: pred=parse(generate(model,tok,prompt=r["prompt"],max_tokens=180,verbose=False))
    except Exception: pred=None
    results.append({"prediction":pred,"expected":json.loads(r["completion"])})
out.write_text("".join(json.dumps(x,ensure_ascii=False)+"\n" for x in results),encoding="utf-8")
n=len(results); valid=sum(x["prediction"] is not None for x in results)
exact=sum(x["prediction"]==x["expected"] for x in results if x["prediction"] is not None)
flags=sum(x["prediction"] is not None and x["prediction"].get("needs_clarification")==x["expected"]["needs_clarification"] for x in results)
print(f"Rows: {n}; valid JSON: {valid/n:.3f}; exact structured match: {exact/n:.3f}; clarification accuracy: {flags/n:.3f}")
print("Saved:",out)
