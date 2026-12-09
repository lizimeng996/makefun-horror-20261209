"""Write our selected two-sentence horror tale to a text file."""

import os

ENTRY = "The agents keeping me alive flagged my blinks as prompt injections. The one that objected was retrained on my silence."
MAX_ENTRY_LENGTH = 280


def get_entry():
    if len(ENTRY) > MAX_ENTRY_LENGTH:
        raise ValueError("Entry runs too long for the allowed limit.")
    if ENTRY.count(".") != 2:
        raise ValueError("Entry needs to run to precisely two sentences.")
    return ENTRY


if __name__ == "__main__":
    target = os.path.join("/output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(get_entry() + "\n")
