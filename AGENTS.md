# Working on MBoard AI

Read README.md, ROADMAP.md and the relevant area guide first. Check the
current milestone and existing experiment reports. Production code lives in
separate repositories; leave it untouched unless explicitly requested.

- Preserve offline inference and Burmese Unicode text. Keep raw and normalized
  forms distinct. Explain any change to punctuation, spacing or script.
- This repository is public. Never commit personal messages, recordings,
  private evaluation items, tokens, weights or run caches. Check staged files
  explicitly. Follow CONTRIBUTING.md for data and license review.
- Never send private data or held-out tests to a teacher. Treat generated
  examples as drafts. Require independent Burmese review for quality claims.
- Before fetching large assets, executing upstream model code, starting paid
  jobs or publishing artifacts, review the source and confirm scope and cost
  with the maintainer. On the maintainer's Mac follow `~/AGENTS.md` for network
  access and restoration. Keep paths portable.
- Prefer a small reproducible baseline. Log revisions, splits, settings,
  seeds, hardware, metrics and failures using experiments/TEMPLATE.md.
  Separate estimates, upstream figures and local measurements.
- Run `python3 scripts/check_examples.py` and relevant focused checks. Inspect
  `git diff --check` and the staged diff. Update affected guides and roadmap
  when decisions change. Never mark unrun experiments complete.
- For requested commit-and-push work, finish on `main`, verify the working
  tree and compare HEAD with `origin/main`. Preserve unrelated changes.
