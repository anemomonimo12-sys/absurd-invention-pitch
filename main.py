"""One-Sentence Absurd Invention Pitch.

Writes a single original sentence pitching a ridiculous invention that
fixes a tiny everyday annoyance to /output/entry.txt.

The pitch: a headphone cable that untangles itself overnight, so the
daily five-minute knot-wrestling ritual before your first song disappears.
The program is deterministic -- the sentence is a constant -- and it
validates the house gate (UTF-8 text, 1-220 characters, a single
sentence, not only whitespace) before writing the file.
"""

import os

PITCH = (
    "A self-untangling headphone cable that spends the night quietly undoing "
    "its own knots out of spite, so your morning starts with music instead "
    "of a wrestling match."
)

MAX_CHARS = 220


def validate_pitch(text):
    """Check the pitch against the house gate; raise ValueError if it fails."""
    if not text or not text.strip():
        raise ValueError("pitch must not be empty or only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"pitch must be at most {MAX_CHARS} chars, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("pitch must be exactly one sentence ending with '.'")
    text.encode("utf-8")  # must be valid UTF-8
    return text


def write_entry(text, path="/output/entry.txt"):
    """Write the validated pitch to the entry file, creating dirs as needed."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(validate_pitch(PITCH.strip()))


if __name__ == "__main__":
    main()
