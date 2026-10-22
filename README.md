# Hajeri Operator

**An Arabic–English language model by Mohamed Al Hajeri, an independent builder in Abu Dhabi.**

This repository records Operator's development through dated updates, evaluation evidence and versioned instructions for running the model. The intended release is open weights. Training methodology is not included.

> **Private preparation — not a public release.** Model packaging, licensing and independent reproduction instructions are still being finalized. The results below are a draft transcription of supplied evaluation output, not a reproduction by this repository.

## Current checkpoint

| Item | Status |
|---|---|
| Checkpoint | U15600 |
| Architecture | Approximately 1.136B parameters; dense decoder |
| Languages of focus | Arabic and English |
| Model stage | Base checkpoint; further training planned |
| Training-token total | Pending reconciliation of counters across restarts |
| User inference kit | Being finalized and tested |
| Public weights and license | Release decision pending |

## Evaluation snapshot

Reported U15600 results, zero-shot. These runs used the `hajeri_operator` adapter. Different task metrics are kept separate; there is no combined leaderboard score.

| Task | Accuracy | Normalized accuracy | Reported batch size |
|---|---:|---:|---:|
| ARC Easy | 49.03% | 45.37% | 64 |
| ARC Challenge | 21.08% | 23.89% | 64 |
| HellaSwag | 30.36% | 34.18% | 64 |
| WinoGrande | 52.09% | — | 64 |
| ArabicMMLU | 29.31% | — | 32 |
| MMLU | 24.73% | — | 32 |
| MMLU continuation | 26.09% | — | 32 |
| CommonsenseQA | 20.15% | — | 32 |
| LAMBADA OpenAI | 16.09% | — | 32 |
| OpenBookQA | 18.20% | 29.20% | 32 |
| PIQA | 62.51% | 62.30% | 32 |
| SciQ | 79.60% | 73.00% | 32 |

Read the [evidence status](evidence/README.md) before interpreting or comparing these numbers. The ArabicMMLU option-count audit gives an overall random-choice baseline of approximately 29.3%. The inspected SciQ prompt includes supporting context. These results do not establish superiority over another model or training method.

## Follow and reproduce the work

- [Development journal](updates/README.md): dated changes, findings and corrections.
- [Run your own tests](docs/run-your-own-tests.md): release instructions being prepared.
- [Evidence and corrections](evidence/README.md): what supports each result and what is still missing.
- [Contribution guide](CONTRIBUTING.md): report reproducible observations, including failures.

Each final kit will be identified by a release version and file hashes. An older result will keep its original kit and settings rather than silently inherit newer ones.

## Collaboration and support

The project welcomes reproducible evaluations, Arabic-language testing and conversations about compute sponsorship. Contact Mohamed through this repository's issues when the project opens. Funding milestones and deliverables will be stated before any sponsorship proposal; no future score is promised.

Repository visibility, model licensing and the first public announcement require Mohamed's explicit release decision. There is no license grant for weights or code in this preparation repository yet.
