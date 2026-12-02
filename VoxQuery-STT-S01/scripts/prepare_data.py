#!/usr/bin/env python3
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; DATA=ROOT/"data"
def read(name):
    rows=[]
    for n,line in enumerate((DATA/name).read_text(encoding="utf-8").splitlines(),1):
        x=json.loads(line)
        assert set(x)=={"prompt","completion"}, f"{name}:{n}: bad keys"
        y=json.loads(x["completion"])
        assert set(y)=={"transcription","enhanced_prompt","needs_clarification","clarification_question"}
        assert isinstance(y["needs_clarification"],bool)
        rows.append(x)
    return rows
train,valid,adds=read("train.jsonl"),read("valid.jsonl"),read("additions.jsonl")
assert len(train)==200 and len(valid)==30, (len(train),len(valid))
(DATA/"train_revised.jsonl").write_text("".join(json.dumps(x,ensure_ascii=False)+"\n" for x in train+adds),encoding="utf-8")
print(f"Validated {len(train)} train, {len(valid)} validation, {len(adds)} additions.")
