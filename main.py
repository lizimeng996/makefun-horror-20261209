"""Two-Sentence AI Horror entry: write the winning story to the entry file."""

import os

STORY = "The agents keeping me alive flagged my blinks as prompt injections. The one that objected was retrained on my silence."
OUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def build_entry() -> str:
    text = STORY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("story out of length bounds")
    endings = sum(text.count(mark) for mark in (". ", "! ", "? "))
    if text.endswith((".", "!", "?")):
        endings += 1
    if endings != 2:
        raise ValueError("story must be exactly two sentences")
    return text


def main() -> None:
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(build_entry() + "\n")


if __name__ == "__main__":
    main()
