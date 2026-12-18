# Contributing

Start with a small reproducible language problem. Explain the intended meaning,
what went wrong and how a reviewer can tell whether the result improved.
Use invented examples in public issues. Never paste real user messages,
keyboard logs, voice notes or identifying details.

## Before adding data

1. Document origin, revision, authorship, generation method, license,
   permitted uses and redistribution rights. Check teacher terms separately.
   If unclear, submit a reference and questions only.
2. For speech, document consent for the specific uses, storage, withdrawal and
   whether synthetic voices are allowed. Keep recordings and consent records
   in approved restricted storage outside the checkout.
3. Label synthetic material and review status. A generated answer is a draft.
   Keep related paraphrases, translations and audio variants in one split.
4. Include only explicitly cleared public examples or aggregate findings
   in a pull request. Identify any separate license in the data directory.

## Checks

Run `python3 scripts/check_examples.py` and `git diff --check` from the root.
Review `git diff --cached` before committing. For experiments, include the
[run report](experiments/TEMPLATE.md) and describe what remains unverified.
