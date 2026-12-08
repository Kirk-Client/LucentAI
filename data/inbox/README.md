# Incremental training inbox

Put one new JSONL file here for each small training generation:

    generation-0001.jsonl
    generation-0002.jsonl

Each line must be a JSON object with a messages array:

    {"messages":[{"role":"system","content":"You are Lucent 1.5, a helpful general-purpose assistant."},{"role":"user","content":"What is 8 times 7?"},{"role":"assistant","content":"8 times 7 is 56."}]}

The incremental notebook processes one inbox file per run. It keeps the original file, records it as processed in state/training_state.json, and blends its examples with a random replay sample from older processed data. Do not edit a file after it is processed; make a new generation file instead.
