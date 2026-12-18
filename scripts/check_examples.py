"""Validate the public translation exercise without downloading a model."""

import json
from collections import Counter
from pathlib import Path

EXAMPLES = Path(__file__).resolve().parents[1] / "datasets/translation/examples.jsonl"
FIELDS = {"id", "family", "direction", "source", "candidate", "check"}


def main():
    seen = set()
    counts = Counter()
    for number, line in enumerate(EXAMPLES.read_text(encoding="utf-8").splitlines(), 1):
        try:
            row = json.loads(line)
            if not isinstance(row, dict) or set(row) != FIELDS:
                raise ValueError(f"expected fields: {sorted(FIELDS)}")
            if any(not isinstance(v, str) or not v.strip() for v in row.values()):
                raise ValueError("all fields must be nonempty strings")
            if row["id"] in seen:
                raise ValueError(f"duplicate ID: {row['id']}")
            if row["direction"] not in {"my-en", "en-my"}:
                raise ValueError("unknown direction")
        except ValueError as error:
            raise SystemExit(f"{EXAMPLES.name}:{number}: {error}") from error
        seen.add(row["id"])
        counts[row["direction"]] += 1
        print(f"{row['id']} [{row['direction']}] {row['source']}")
        print(f"  Draft: {row['candidate']}\n  Review: {row['check']}\n")
    if len(counts) != 2:
        raise SystemExit("Include examples in both directions.")
    print(f"Structure OK: {counts['my-en']} my-en, {counts['en-my']} en-my.")


if __name__ == "__main__":
    main()
