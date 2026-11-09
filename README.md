# Hajeri Operator

**العربية أولاً:** Operator عائلة نماذج عربية وإنجليزية أعمل على تطويرها من الإمارات، مع تدريب مستمر ومراحل جديدة قيد الإعداد.

**English:** Operator is an Arabic–English model family developed by Mohamed Al Hajeri in the UAE. Training continues, and new stages are being prepared.

> **حالة التطوير:** التدريب مستمر. الأوزان الحالية لقطات مرحلية؛ وأي أوزان ناتجة عن تدريب لاحق ستُقيّم وتُنشر كإصدار مستقل.
>
> **Development status:** Training is ongoing. Current weights are intermediate snapshots; any weights from later training will be evaluated and released as a separate version.

This private repository keeps the development journal, evaluation caveats and release notes. Model weights and access settings are managed on Hugging Face.

## نماذج Operator | The Operator family

- [Operator-1B](https://huggingface.co/CULUREYES-stack/Operator-1B) — Arabic and English.
- [Operator-4B](https://huggingface.co/CULUREYES-stack/Operator-4B) — Arabic and English; conversational ability.
- [Operator-4B GGUF](https://huggingface.co/CULUREYES-stack/Operator-4B-GGUF) — currently private while the next training decision is evaluated.

Model-card access may be gated. Check each Hugging Face page for its current access and license terms.

## Current work

Training and evaluation continue. A capability-focused training stage is being prepared as a separate candidate. The GGUF artifact is being held private until that work is assessed; no new weights or capability results are claimed here.

## Evaluation snapshot

The following author-reported results are from an early 1.136B checkpoint and are included as a historical baseline. They are zero-shot accuracy percentages from separate tasks; they are not combined into a single score.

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

Read [evidence status](evidence/README.md) before interpreting or comparing these figures. The source output and evaluation setup have not yet been archived here for independent reproduction. The ArabicMMLU option-count audit gives an overall random-choice baseline of approximately 29.3%; the inspected SciQ prompt included supporting context. These results do not establish superiority over another model or training method.

## Follow the work

- [Development journal](updates/README.md) — dated milestones and observations.
- [Evidence status](evidence/README.md) — what is recorded, provisional or missing.
- [Run your own tests](docs/run-your-own-tests.md) — reproducibility instructions.
- [Contributing](CONTRIBUTING.md) — report reproducible observations, including failures.

The journal records milestones without promising a future score. Evaluation numbers remain tied to their checkpoint, prompt format and settings.

## Credits and contact

This is an independent project by Mohamed Al Hajeri. The work has been supported by [AWS Cloud](https://aws.amazon.com/) credits and [NVIDIA Inception](https://www.nvidia.com/en-us/startups/). Reproducible evaluations, Arabic-language testing and conversations about compute support are welcome through repository issues when the repository opens.
