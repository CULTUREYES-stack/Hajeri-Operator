# Run your own tests

**Preparation only. The final tested inference package is not attached yet.**

The future release will contain model-only weights, the native architecture, tokenizer vocabulary and codec, model configuration, chat template, generation configuration and a pinned dependency list. It must load independently of the development workshop.

## Release gate

Before replacing this page with runnable commands:

1. Pin the exact checkpoint and kit hashes. Confirm the final weights exclude optimizer and private training state.
2. Reconcile the documented turn-ending behaviour with the shipped generation configuration.
3. Verify encoding against training evidence, then record batch/padding and cached/uncached numerical checks on the target hardware.
4. Test loading, plain completion, native chat and evaluation from a clean environment using only the released files.
5. Save the actual commands, package versions, outputs and known limits. Select and include the intended license.

## Two explicitly labeled uses

**Native conversation:** use the released tokenizer's tokenized chat API, including its operator response prefix. Preserve the model's turn-by-turn encoding. Do not assume that rendering a template to text and re-encoding it produces the same IDs. The tested release will show the exact call.

**Benchmark reproduction:** use the task's recorded prompt, shots, answer processing and stop rules. Native-chat experiments or modified stopping rules are separate runs with explicit labels. Save full prompts, raw generated IDs/text where available, processed responses, reference answers and scores.

## Version policy

Every published result identifies its kit version. Later codec, template, precision or stopping changes get a new version and an explanation. Never overwrite old evidence with new behaviour under the old version name.

The current local release folder remains a draft and is not copied automatically into this repository. No runnable inference command is claimed as validated here yet.
