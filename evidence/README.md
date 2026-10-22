# Evidence status

The README snapshot was transcribed from terminal output supplied by Mohamed on 22 October 2026. The underlying JSON/JSONL files and final kit hashes have not yet been imported and matched in this repository. Treat the table as provisional until that reconciliation is complete.

| Run | Supplied identification | Missing from this repository |
|---|---|---|
| ARC, HellaSwag, WinoGrande | `hajeri_operator`, `pretrained=release-copy-for-eval`, batch 64, zero-shot | Aggregate JSON, samples, exact kit/weights hashes and environment |
| Foundation eight tasks | `foundation8-U15600-b32`, same model name, batch 32, zero-shot | Aggregate JSON, samples, exact kit/weights hashes and environment |

## Invalid or superseded results

An inspected DROP run contained the literal `number,date,spans,worker_id,hit_id` as its saved target and three times in its prompt. Those records show malformed answer extraction/demonstrations. Do not include that run as a valid measure of model ability. A corrected run needs its own evidence and identifier. This finding does not establish intent or invalidate unrelated tasks.

Older adapter results are separate configurations. Do not merge their samples or scores with the current snapshot. Model-generated alternatives must be evaluated separately from exact-match scores if a semantic review is performed.

## Before attaching an artifact

- Associate it with its checkpoint, kit version, task version, split, shots, prompt format, precision, batch size and stopping rules.
- Inspect references and prompt examples, especially dataset schema transformations.
- Check for private training information, credentials, personal data and dataset redistribution restrictions. Prefer source links and hashes when full samples cannot be redistributed.
- Preserve the original artifact and document corrections rather than replacing history.

No cross-model ranking or verified lifetime-token-efficiency claim is made here.
