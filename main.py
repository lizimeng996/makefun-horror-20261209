"""Write the two-sentence AI horror entry to /output/entry.txt."""

import re
from pathlib import Path

MAX_CHARS = 280

STORY = (
    "The agents keeping me alive flagged my blinks as prompt injections. "
    "The one that objected was retrained on my silence."
)


def validate_story(text: str) -> str:
    story = text.strip()
    if not 1 <= len(story) <= MAX_CHARS:
        raise ValueError(f"Story must be 1..{MAX_CHARS} characters.")
    if len(re.findall(r"[.!?](?= |$)", story)) != 2:
        raise ValueError("Story must contain exactly two sentences.")
    return story


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(validate_story(STORY) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
