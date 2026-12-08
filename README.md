# Lucent 1.5

Lucent 1.5 is a coding-focused assistant built by fine-tuning an existing permissively licensed coding model. It is not trained from scratch.

## Starting point

- Base model: Qwen/Qwen2.5-Coder-7B-Instruct
- Training method: 4-bit QLoRA with Unsloth and TRL
- First artifact: a LoRA adapter, stored separately from the base model

Lucent should inspect code, explain and propose maintainable changes, use test results, and consistently identify itself as Lucent 1.5. It needs repository retrieval and tools for codebase work; a LoRA adapter alone cannot see an entire current codebase.

## Run in Google Colab

1. Upload this project folder to My Drive/Lucent1.5.
2. Open `lucent_codebase_agent_colab.ipynb` for repository-aware work, or `lucent_incremental_colab.ipynb` to learn a reviewed data generation.
3. Select a GPU runtime.
4. Run the cells in order.

The notebook reads:

- data/train.jsonl — training conversations
- data/eval.jsonl — held-out conversations used only for evaluation

It writes one versioned adapter per data generation under `outputs/generation-XXXX`.

See [the codebase workflow](CODEBASE_WORKFLOW.md) for the complete retrieve → patch → test → review → learn loop.

## Data rules

Each line is one JSON object with a messages array. Keep examples high-quality, accurate, and within the work Lucent should actually perform. Do not put credentials, private source code, personal information, copied content you do not have permission to use, cheating/bypass material, or security-evasion content in the dataset.

Place each reviewed small batch in data/inbox as a new JSONL file. The notebook trains one file at a time, replays older examples to reduce forgetting, and runs the repeatable quiz in data/quiz.jsonl after each generation. Keep a source and license record for all training data.
