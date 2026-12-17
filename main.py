"""One excuse for being late, performed in a single line.

The excuse works because the evidence is the joke: two exact clock
times, 8:04 and 8:31, quietly prove a twenty-seven-minute delay while
the street magician turns the narrator into the closing act. It stays
sayable to a manager, harmless, and tight enough for the 140-character
gate, with the punchline saved for the final clause.
"""

import os
from pathlib import Path


ENTRY = (
    "Sorry I'm late: a street magician borrowed my watch at 8:04, "
    "made it vanish, and returned it at 8:31 to applause — "
    "I was his finale."
)

BEATS = ("8:04", "made it vanish", "8:31", "applause", "I was his finale.")


def delay_minutes(text):
    """Read the two clock times in the line and return the gap."""
    times = []
    for token in text.replace(",", " ").split():
        if ":" in token and token.replace(":", "").isdigit():
            hours, minutes = token.split(":")
            times.append(int(hours) * 60 + int(minutes))
    assert len(times) == 2, "the excuse needs exactly two clock times"
    return times[1] - times[0]


def check_entry(text):
    """Hold the line to the contest gate and to its own joke beats."""
    assert text == text.strip(), "no outer whitespace"
    assert "\n" not in text and "\r" not in text, "one line only"
    assert 1 <= len(text) <= 140, "gate is 1-140 characters"
    assert text.startswith("Sorry I'm late:"), "must open as an excuse"
    for beat in BEATS:
        assert beat in text, f"missing beat: {beat}"
    assert delay_minutes(text) == 27, "8:04 to 8:31 is 27 minutes late"
    return text


def spoken_seconds(text, words_per_minute=150):
    """Estimate how long the excuse takes to say to a manager."""
    words = len(text.split())
    return round(words / words_per_minute * 60, 1)


def destination():
    """Resolve where entry.txt belongs, honouring the runner override."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    entry = check_entry(ENTRY)
    path = destination()
    path.write_text(entry + "\n", encoding="utf-8")
    print(
        f"characters={len(entry)} delay={delay_minutes(entry)}min "
        f"words={len(entry.split())} spoken={spoken_seconds(entry)}s "
        f"path={path}"
    )


if __name__ == "__main__":
    main()
