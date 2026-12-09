#!/usr/bin/env python3
"""List the words a song may use around its target words (plan.md, "Which words may appear").

Usage: python3 tools/allowed_words.py B1-07 [--previews 30]

Prints three groups:
  targets  - the song's own words (main + derived)
  allowed  - known words, all lower levels, and earlier songs of the same level
  previews - a sample of words from later songs (use at most 1-2 per song)
"""
import csv, sys, random
from pathlib import Path

LEVELS = ["A1", "A2", "B1"]
ROOT = Path(__file__).resolve().parent.parent


def song_key(sid):
    level, num = sid.split("-")
    return (LEVELS.index(level), int(num))


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sid = sys.argv[1]
    n_prev = int(sys.argv[sys.argv.index("--previews") + 1]) if "--previews" in sys.argv else 30
    me = song_key(sid)
    targets, allowed, later = [], [], []
    with open(ROOT / "data" / "vocabulary.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["Type"] == "Word group":
                continue
            label = f'{r["Word"]} ({r["English"]})'
            if r["Known"] == "TRUE":
                allowed.append(label)
            elif r["Song #"] == sid:
                targets.append(label)
            elif r["Song #"] and song_key(r["Song #"]) < me:
                allowed.append(label)
            elif r["Song #"]:
                later.append(label)
    random.seed(sid)
    print(f"# {sid}\n\n## targets ({len(targets)})\n" + "\n".join(targets))
    print(f"\n## allowed ({len(allowed)})\n" + ", ".join(allowed))
    print(f"\n## previews (sample of {min(n_prev, len(later))} from {len(later)})\n"
          + ", ".join(random.sample(later, min(n_prev, len(later)))))


if __name__ == "__main__":
    main()
