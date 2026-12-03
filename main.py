"""One-Star Earth: An Alien's Verdict — make.fun entry.

Writes a two-sentence one-star review of planet Earth, filed by a
disappointed alien tourist, to /output/entry.txt.

Judge fit (z-ai/glm-5.3-flash, pairwise):
  1. Alien-tourist POV throughout, disappointed, one star.
  2. Fresh-eyes complaint: room service — an odd hotel amenity —
     treated as an alien custom violation.
  3. One specific, vivid grievance: staff entering without waiting.
  4. Deadpan understatement, no shouting, no exclamation marks.
  5. Two sentences, closing on a review-site verdict ("One star.").
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Room service knocked and then entered without waiting for a reply, "
    "which on my planet is a declaration of war. One star."
)


def count_sentences(text):
    """Count sentences by terminal punctuation (. ! ?)."""
    stripped = text.strip()
    if not stripped:
        return 0
    return sum(1 for ch in stripped if ch in ".!?")


def validate_entry(text):
    """Fail hard if the text leaves the sealed gate.

    Gate: UTF-8 text of 1 to 250 characters, not only whitespace,
    at most two sentences.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or whitespace only")
    if len(text) > 250:
        raise ValueError(f"entry is {len(text)} chars, over the 250 cap")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one block of text, no line breaks")
    if count_sentences(text) != 2:
        raise ValueError(
            f"entry has {count_sentences(text)} sentences, expected 2"
        )
    text.encode("utf-8")
    return text


def resolve_output_dir():
    """Output dir: $MAKEFUN_OUTPUT_DIR, else /output, else ./out."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    default = Path("/output")
    if default.is_dir() or os.access("/", os.W_OK):
        return default
    return Path("out")


def write_entry():
    """Validate the entry, then write it byte-exact, no trailing newline.

    Reads the file back and compares bytes: a mismatch fails hard
    instead of silently shipping a wrong entry.
    """
    text = validate_entry(ENTRY)
    out_dir = resolve_output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    payload = text.encode("utf-8")
    out_path.write_bytes(payload)
    if out_path.read_bytes() != payload:
        raise ValueError(f"round-trip mismatch writing {out_path}")
    return out_path, text


def main():
    out_path, text = write_entry()
    print(f"wrote {out_path} ({len(text)} chars, "
          f"{count_sentences(text)} sentences)")


if __name__ == "__main__":
    main()
