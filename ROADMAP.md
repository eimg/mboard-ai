# Roadmap

Our first release candidate should improve everyday Burmese ↔ English
translation without making the keyboard harder to use. Each milestone ends
with a decision. A negative result is worth recording.

## 0 · Research foundation

- [x] Map the existing mobile models and tools.
- [x] Establish data boundaries and a reproducible experiment template.
- [x] Provide a small public translation exercise with a local checker.

## 1 · Measure the translator — next

- [ ] Reproduce the current 210M model on desktop. Pin the checkpoint,
      tokenizer, preprocessing, decoding settings and software versions.
- [ ] Compare desktop output with the shipping mobile decoder on the public
      examples. Explain mismatches before attributing errors to weights.
- [ ] Have bilingual reviewers write an initial 50 independent situations per
      direction. Include chat, polite requests, speech transcripts, mixed
      scripts, names, numbers, time and negation. Expand toward 1,000 per
      direction as review capacity allows.
- [ ] Keep development and final test families separate. Record error counts
      by direction and category, plus a general-text control set.
- [ ] Measure installed and download sizes, peak memory, cold start and warm
      latency on named devices. Set acceptable limits before training.

**Decision:** Pick one frequent, consequential error. Check whether a decoder
or normalization fix solves it before spending compute on adaptation.

## 2 · Run a small translation experiment

- [ ] Confirm training and redistribution rights for every source and teacher.
- [ ] Write a reviewed pilot set for the chosen error. Compare human examples
      alone with human plus filtered synthetic variants at matched compute.
      Scale toward 10k–50k pairs only if the pilot warrants it.
- [ ] Compare the unchanged model with a low-cost adaptation such as LoRA.
      Try retaining general examples to protect broader translation quality.
- [ ] Blindly compare outputs on unseen situations. Report wins, ties,
      losses, critical meaning errors and uncertainty separately per direction.

**Decision:** Advance only if reviewers prefer the candidate and critical
errors and general-text quality meet limits set in advance. Otherwise document
the failure and revise the hypothesis.

## 3 · Prove it on phones

- [ ] Merge any adapters, repack using the existing mobile format where
      compatible, and repeat evaluation on the actual packaged weights.
- [ ] Run the [export checks](export/) on both platforms. Compare against
      the same baseline on the same hardware, including keyboard memory.
- [ ] Publish a model card, attribution, checksums, limitations and rollback
      instructions before proposing an opt-in integration in the apps.

**Decision:** Keep the existing model available until the candidate passes
both language and device checks. Explore an 84M student separately if download
size is still a barrier.

## 4 · Shared language resources

- [ ] Build reviewed written/spoken pairs for amounts, phone numbers, dates,
      abbreviations and code-switching. Start with deterministic rules.
- [ ] Compare pronunciation dictionaries and contextual prediction on unseen
      words. Grow toward 500 reviewed pronunciation challenges.
- [ ] Evaluate whether correction and next-word prediction benefit from the
      same resources without changing intended text.

## 5 · Dictation

- [ ] Audit the ASR vocabulary and measure errors on consented, speaker-held-out
      human speech. Separate microphone, noise and speaking-style effects.
- [ ] Compare decoding changes and constrained candidate ranking with acoustic
      fine-tuning. Measure false corrections on already correct transcripts.
- [ ] Test synthetic augmentation against a real-speech-only baseline. Keep
      it only if it helps unseen human speakers without harming critical details.

## 6 · Read aloud

- [ ] Isolate text normalization, phoneme, acoustic and audio-join failures.
- [ ] Verify training checkpoint availability, voice consent and synthetic
      speech rights before attempting a compact voice.
- [ ] Compare voices in blinded listening sessions and measure long-form
      playback, time to first audio, memory and pack size on devices.

## Open decisions

Training framework, teacher, hardware, budget, data volume and target devices
remain open. The quantities above are planning targets. Record changes and
their evidence in [experiments](experiments/).
