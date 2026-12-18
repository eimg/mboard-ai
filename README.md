# MBoard AI

Research for offline Burmese translation, dictation and read-aloud in
[MBoard](https://github.com/eimg/mboard) and [MSpeech](https://github.com/eimg/mspeech).

**First question:** Can a small translator learn everyday Burmese better while
keeping the same phone download, memory budget and response time?

Consider the difference between **မသွားရဘူး** (must not go) and
**မသွားလို့မရဘူး** (have to go). A fluent translation can still reverse the
meaning. We'll start by measuring errors like these, then use reviewed examples
to teach existing models where they struggle.

Large models can help generate practice material during development. The goal
is for every feature to work on the phone without sending text or audio to a
server or charging per request.

## Start here

This is the research scaffold. There are no trained MBoard AI checkpoints or
benchmark scores yet. Try the public translation examples with Python 3.9+:

```sh
python3 scripts/check_examples.py
```

This checks the examples and prints their review prompts. It needs no packages,
network, model or GPU. To try the first manual comparison, follow the
[translation exercise](evaluation/translation/README.md).

| Area | What belongs here |
| --- | --- |
| [Roadmap](ROADMAP.md) | Milestones, evidence and decisions still open |
| [Resources](RESOURCES.md) | Existing checkpoints, tools, licenses and mobile constraints |
| [Datasets](datasets/) | Language resources, provenance and review |
| [Evaluation](evaluation/) | Independent tests and regression checks |
| [Training](training/) | Planned adaptation experiments |
| [Experiments](experiments/) | Reproducible run reports |
| [Export](export/) | iOS and Android validation |

See [Contributing](CONTRIBUTING.md) before sharing data. The [MIT license](LICENSE)
covers original project code and documentation. External models and datasets
retain their own terms.
