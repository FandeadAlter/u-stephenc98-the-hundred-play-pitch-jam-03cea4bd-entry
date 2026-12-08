#!/usr/bin/env python3
"""Write an original four-line game pitch for The Hundred-Play Pitch Jam."""

from pathlib import Path

PITCH_LINES = [
    "Name: Gravity Borrower",
    (
        "Hook: A tiny platformer where you steal gravity from falling crates, "
        "balloons, and magnets to turn every ceiling into a floor."
    ),
    (
        "Core loop: In the first 30 seconds you tap an object to borrow its "
        "pull, sling through a one-screen vault, grab the key, and escape "
        "before your borrowed gravity expires."
    ),
    (
        "Why replay: Each run shuffles vaults, objects, and gravity timers, "
        "so familiar rooms demand new routes; short daily seeds and "
        "unlockable borrow tricks keep you chasing cleaner escapes."
    ),
]

EXPECTED_PREFIXES = ("Name:", "Hook:", "Core loop:", "Why replay:")
MAX_WORDS = 120
MAX_CHARACTERS = 800


def validate(lines: list[str]) -> str:
    """Return the pitch text, raising ValueError if it breaks the brief."""
    if len(lines) != 4:
        raise ValueError(f"pitch must have exactly 4 lines, got {len(lines)}")
    for line, prefix in zip(lines, EXPECTED_PREFIXES):
        if not line.startswith(prefix):
            raise ValueError(f"line must start with {prefix!r}: {line!r}")
        if not line[len(prefix):].strip():
            raise ValueError(f"line has no content after {prefix!r}")
        if "\n" in line or "\r" in line:
            raise ValueError("each pitch line must be a single line")

    text = "\n".join(lines)
    word_count = len(text.split())
    if word_count > MAX_WORDS:
        raise ValueError(f"pitch is {word_count} words; limit is {MAX_WORDS}")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"pitch is {len(text)} characters; limit is {MAX_CHARACTERS}"
        )
    return text


def write_pitch(text: str) -> Path:
    """Write to /output/entry.txt, falling back to ./output/entry.txt."""
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(text + "\n", encoding="utf-8")
        return primary
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text + "\n", encoding="utf-8")
        return fallback


def main() -> None:
    text = validate(PITCH_LINES)
    destination = write_pitch(text)
    print(text)
    print(f"\nWrote {destination} ({len(text.split())} words, {len(text)} characters)")


if __name__ == "__main__":
    main()
