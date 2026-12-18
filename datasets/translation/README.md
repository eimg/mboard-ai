# Public translation examples

[examples.jsonl](examples.jsonl) contains original AI-drafted examples for
this project, offered under the repository's MIT license. They have no native
review yet. These are public demonstrations only. Exclude these families from
training and scored evaluation.

Each UTF-8 line contains a unique `id`, related-example `family`, `direction`
(`my-en` or `en-my`), `source`, one possible `candidate`, and a `check` for
reviewers. Several answers may be valid. Preserve ambiguity where context
is missing. See the [exercise](../../evaluation/translation/).
