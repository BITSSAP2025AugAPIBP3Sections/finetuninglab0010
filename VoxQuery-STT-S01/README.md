# VoxQuery — Speech-to-Text Prompt Refinement (S01)

## Objective
This submission adapts the course fine-tuning workflow to VoxQuery. Whisper continues to convert microphone audio into a raw transcript. A fine-tuned text model then cleans obvious disfluencies, improves punctuation, and shapes the transcript into a document-search question. If the transcript is genuinely ambiguous, it asks for clarification rather than inventing context.

**Scope:** this fine-tunes the post-ASR text-refinement stage. It does not fine-tune Whisper's acoustic speech recognition or claim improved noise/accent recognition. All included data is synthetic.

## Required output
The model returns JSON with exactly four keys:
`transcription`, `enhanced_prompt`, `needs_clarification`, `clarification_question`.

It must preserve intent, names, identifiers and numbers; it must not add facts, document titles or page references that were not spoken.

## Structure
- `data/train.jsonl`: 200 synthetic training examples
- `data/valid.jsonl`: 30 held-out synthetic validation examples
- `data/additions.jsonl`: 10 reviewed correction examples for Adapter B
- `scripts/prepare_data.py`: validates data and creates revised training data
- `scripts/evaluate.py`: runs inference and reports evaluation metrics
- `scripts/compare_runs.py`: compares baseline, Adapter A and Adapter B
- `configs/lora.yaml`: example MLX-LM LoRA settings
- `REPORT_TEMPLATE.md`: report to complete with measured results

## macOS setup (Apple Silicon)
```bash
cd VoxQuery-STT-S01
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install mlx-lm
python scripts/prepare_data.py
```
Default model: `mlx-community/Qwen3-0.6B-4bit`. Confirm the model identifier and `mlx_lm.lora --help` against the MLX-LM version installed on your Mac. The first model load downloads model files.

## Experiment workflow

### 1. Baseline
```bash
python scripts/evaluate.py --model mlx-community/Qwen3-0.6B-4bit --split valid --output runs/base-valid.jsonl
```

### 2. Adapter A
Train LoRA using the training set:
```bash
mlx_lm.lora --config configs/lora.yaml
```
The exact CLI flags and dataset keys can vary by MLX-LM release. Check `mlx_lm.lora --help`; configure it to use `data/train.jsonl`, save to `adapters/adapter_a`, and use `data/valid.jsonl` for validation. Do not silently assume training succeeded.

Evaluate:
```bash
python scripts/evaluate.py --model mlx-community/Qwen3-0.6B-4bit --adapter adapters/adapter_a --split valid --output runs/adapter-a-valid.jsonl
```

### 3. Error analysis and additions
Inspect at least five Adapter A errors. Review/edit the ten examples in `data/additions.jsonl`, then run:
```bash
python scripts/prepare_data.py
```
This creates `data/train_revised.jsonl` with the original 200 rows plus 10 additions. Train Adapter B from the original base model (not from Adapter A), using the revised file and output path `adapters/adapter_b`.

### 4. Adapter B and comparison
```bash
python scripts/evaluate.py --model mlx-community/Qwen3-0.6B-4bit --adapter adapters/adapter_b --split valid --output runs/adapter-b-valid.jsonl
python scripts/compare_runs.py --base runs/base-valid.jsonl --adapter-a runs/adapter-a-valid.jsonl --adapter-b runs/adapter-b-valid.jsonl
```

## Evaluation
- Valid JSON rate
- Exact structured match rate
- Clarification-flag accuracy
- Manual intent preservation and entity/number retention
- Manual check for invented context

Exact match is strict; a semantically correct paraphrase may not match the reference exactly. Report the measured scores and include manual error analysis.

## VoxQuery integration
Keep the current Whisper service. After transcription, pass the transcript to the refinement model. If `needs_clarification` is true, display `clarification_question`; otherwise pass `enhanced_prompt` to the existing RAG question endpoint. Typed text queries should continue to work as before.

```text
Microphone → Whisper STT → transcript refinement → enhanced_prompt → RAG → sourced answer → optional TTS
```

Do not send raw audio to the text model.
