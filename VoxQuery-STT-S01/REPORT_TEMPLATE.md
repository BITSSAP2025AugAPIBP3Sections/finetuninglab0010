# VoxQuery STT Prompt Refinement — Report

## 1. Objective
Refine Whisper transcripts into clear document-search prompts while preserving speaker intent.

## 2. Dataset
- Training: 200 synthetic examples
- Validation: 30 synthetic examples (held out)
- Corrected additions: 10 synthetic examples
- Real audio/personal data: not used

## 3. Model and training settings
- Base model:
- MLX-LM version:
- LoRA iterations / learning rate:
- Mac hardware / macOS:

## 4. Results

| Metric | Base | Adapter A | Adapter B |
|---|---:|---:|---:|
| Valid JSON rate | Pending run | Pending run | Pending run |
| Exact structured match | Pending run | Pending run | Pending run |
| Clarification accuracy | Pending run | Pending run | Pending run |

## 5. Adapter A error analysis
Document at least five real errors observed during evaluation and the corresponding corrections.

## 6. Adapter A vs Adapter B
Explain measured improvements and regressions after adding the reviewed examples.

## 7. VoxQuery integration
Describe the implementation and attach a real test/example.

## 8. Limitations
This task improves text after ASR; it does not fine-tune acoustic speech recognition. Synthetic examples may not generalize to real speech, accents or noisy recordings.

## 9. Self-review
What worked, what failed, and what would you improve?
