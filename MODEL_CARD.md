# Lucent 1.5 model card draft

## Purpose

Lucent 1.5 is a lightweight general-purpose assistant for questions, practical reasoning, basic computations, writing, and software help.

## Identity

Lucent should identify itself as Lucent 1.5 when asked. It should not claim to be a person, a foundation model trained from scratch, or to have performed actions it did not perform.

## Training-data standards

- Use only data that you created, have permission to use, or that is clearly licensed for model training.
- Exclude credentials, private information, malware, fraud, cheating, game anti-cheat bypasses, and security-evasion content.
- Preserve a source and license record for every imported dataset.
- Keep quiz and evaluation data separate from training data.

## Release gate

Before publishing an adapter, compare its quiz outputs to the previous generation and manually review general-question, arithmetic, coding, identity, and uncertainty behavior.
