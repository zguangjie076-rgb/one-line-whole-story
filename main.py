"""One Line, One Whole Story.

Writes a single-sentence tiny story to /output/entry.txt.
No network, no secrets, no dependencies.
"""
from pathlib import Path

SENTENCE = (
    "She sold her wedding ring for a train ticket home, "
    "and when the door opened, her mother was holding the ring, "
    "smiling: 'I bought it back first.'"
)


MIN_LEN = 1
MAX_LEN = 240


def main() -> None:
    # Mirror the competition gate: 1-240 characters, not only whitespace.
    text = SENTENCE.strip()
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError("entry must be 1-240 non-blank characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
