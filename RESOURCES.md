# Starting resources

Inventory based on [MBoard at f2a4fe9](https://github.com/eimg/mboard/tree/f2a4fe991f04f5e5baaecfcb79874737b4fcc6b4).
Start with its [third-party notices](https://github.com/eimg/mboard/blob/f2a4fe9/THIRD_PARTY_NOTICES.md)
and [product requirements](https://github.com/eimg/mboard/blob/f2a4fe9/PROJECT_SPEC.md).
These are references; no upstream weights or corpora are bundled here.

## Translation

- [MyanmarTranslator 210M Pro](https://huggingface.co/freococo/MyanmarTranslator-210M-Pro/tree/a54829110fb5e663fadd427c13270fde8636060c):
  bidirectional encoder-decoder, BF16 weights, SentencePiece and training
  artifacts. Review the custom architecture before choosing adapter targets.
- [FineTranslations](https://huggingface.co/datasets/HuggingFaceFW/finetranslations)
  is listed in the model card. Check provenance and permitted uses before reuse.
- [MBoard native decoder](https://github.com/eimg/mboard/blob/f2a4fe9/Translation/EnglishTranslator.mm)
  and [Android translation code](https://github.com/eimg/mboard/tree/f2a4fe9/android/app/src/main/java/org/eimg/mboard/translation).
  MBoard describes a 266 MB download, 10-bit packaging and BF16 expansion.
  Download size does not predict peak memory.

## Dictation

- [Freococo Myanmar ASR](https://huggingface.co/freococo/myanmar_asr):
  23.8M-parameter Conformer CTC model according to its authors. Inspect the
  syllable vocabulary and training configuration before planning mixed speech.
- [thura2 ONNX conversion](https://huggingface.co/thura2/freococo-myanmar-asr-onnx)
  and [MBoard preparation script](https://github.com/eimg/mboard/blob/f2a4fe9/Scripts/prepare-dictation.sh).
  Mobile conversion includes 4-bit matrices and FP16 convolutions. Use the
  original training weights for adaptation.

## Read aloud

- [Nara Mini v1](https://huggingface.co/YeeNyunn/nara-mini-v1/tree/3bb67349a64aa700c48964687f02c69635d4eeb9)
  offers four voices. The authors describe synthetic speech from VoxCPM2
  and an uncertain starting Kokoro revision. Verify trainable assets separately.
- [Nara pronunciation frontend](https://github.com/eimg/mboard/blob/f2a4fe9/android/app/src/main/assets/nara/frontend.js),
  [English conversion](https://github.com/eimg/mboard/blob/f2a4fe9/android/tools/nara_english.py)
  and [Mac voice benchmarks](https://github.com/eimg/mboard/blob/f2a4fe9/MacPlayground/RESULTS.md).
  The Mac measurements are useful for designing comparisons; phone limits
  need separate measurements.

## Language resources

- [Burmese word list and notices](https://github.com/eimg/mboard/tree/f2a4fe9/Core/Resources)
  and [reviewed corrections](https://github.com/eimg/mboard/blob/f2a4fe9/Dictionary/corrections.tsv).
  Check Unicode attribution and preserve the original spelling alongside edits.

MBoard lists Apache 2.0 for the three primary model families. Verify each
exact revision, notices and any separate data, voice, tokenizer and runtime
terms before training or redistribution. Pin floating references in run reports.
