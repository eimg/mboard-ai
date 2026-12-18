# First manual comparison

1. Run `python3 scripts/check_examples.py` at the repository root.
2. Copy only the **source** of `my-03` into MBoard's offline translator.
   Record the app version, model revision if known, device and exact output.
3. Ask a bilingual reader which amount the recipient should transfer.
   The intended amount is 5,000. Flag a reversal even if the English is fluent.
4. Repeat for the other [examples](../../datasets/translation/). Use the
   review prompts to judge meaning. A different valid wording is acceptable.

| ID | Observed output | Meaning preserved? | Critical error | Reviewer notes |
| --- | --- | --- | --- | --- |
| my-03 | | | | |

This exercise checks the workflow. For a scored comparison use fresh examples,
randomize output order, conceal model identities and allow ties. Ask reviewers
to rate meaning before naturalness. Record ambiguity and disagreements.
Report changed names, amounts, dates, negation and omitted clauses separately.
