# Evaluation

Use public examples for smoke checks, development cases for iteration and a
locked independent test set for final decisions. Keep the last set outside
the public repository. Define acceptance criteria before inspecting results.

- [Translation](translation/): meaning, tone and factual details.
- [Recognition](recognition/): human speech and faithful transcription.
- [Synthesis](synthesis/): pronunciation, naturalness and playback.
- [Regression](regression/): retained behavior across model and export changes.

Report sample counts, slices, uncertainty and limitations. Record the exact
evaluation revision in each [experiment](../experiments/).
