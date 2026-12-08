# Coding-agent workflow

Fine-tuning changes Lucent's durable behavior; it does not give a 7B model an up-to-date view of a repository or make it able to run tests by itself. For codebase work, every session must combine the current adapter with a checked-out repository, search/read tools, and a test command.

## Per-session loop

1. Clone or update the target repository in Colab (or copy it from Drive).
2. Run `scripts/codebase_context.py` to rebuild `state/codebase-index.jsonl`.
3. Give Lucent only the retrieved files plus the task, then have it propose a small patch.
4. Apply the patch in a branch/worktree and run the repository's normal tests. Do not give Colab credentials, production access, or permission to deploy.
5. Review the diff and test output. Turn confirmed mistakes into a *corrected* training conversation and add it as a **new** JSONL file in `data/inbox/`.
6. Run the incremental notebook. Promote its adapter only if held-out evaluation and the quiz do not regress. Keep the prior adapter otherwise.

The correction in step 5 is the learning signal. Training on raw model answers or unreviewed test logs teaches errors just as readily as correct behavior.

## Colab setup

Use `lucent_codebase_agent_colab.ipynb` for repository-aware inference and `lucent_incremental_colab.ipynb` for a reviewed learning generation. Set `REPO_URL` to a public Git URL, or set it to an empty string and place the repository at `MyDrive/Lucent1.5/codebases/target` yourself. Private repository tokens belong in Colab Secrets, never in this project or a JSONL training file.

Start with `Qwen/Qwen2.5-Coder-7B-Instruct` for this coding-focused project. It is a base model choice, not a replacement for retrieval and tools. The LoRA adapter saved under `outputs/` must always be loaded alongside that exact base model.

## Training examples from failures

Each item should show the desired response after a human has checked the patch and test result. Preserve the task, relevant error/test context, and a concise corrected answer. Do not include secrets, proprietary code without permission, or entire repositories as training examples.

```json
{"messages":[
  {"role":"system","content":"You are Lucent 1.5, a careful coding assistant. Inspect relevant files, make minimal changes, and state test limits."},
  {"role":"user","content":"In a TypeScript API, validation rejects `0` even though zero is valid. What should change?"},
  {"role":"assistant","content":"Do not use a truthiness check for a numeric field. Check explicitly for `undefined` or `null`, add a regression test for `0`, and run the targeted test suite."}
]}
```

Keep `data/eval.jsonl` and `data/quiz.jsonl` fixed and unseen during training. Grow them to at least 20 representative coding tasks before trusting promotion decisions. Include repository navigation, debugging, tests, safe uncertainty, and a task Lucent should refuse or escalate.
