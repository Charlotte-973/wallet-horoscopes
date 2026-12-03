"""A tiny wallet horoscope for next week.

The whole program does one small thing: it drops a single
one-line horoscope into entry.txt, in whatever folder the
MAKEFUN_OUTPUT_DIR variable points at. Nothing is fetched,
nothing is random, and nothing depends on the time of day —
the same sentence comes out every single run.
"""

import os

# The horoscope itself, kept as one plain constant so the
# wording stays exactly as intended, character for character.
# It is written out with no trailing newline, exactly as-is.
HOROSCOPE_LINE = (
    "Next week, you'll check your wallet at 3am: "
    "your only winner is the gas fee that ate your sale."
)


def write_horoscope():
    """Save the horoscope line to entry.txt and make it readable."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    destination = os.path.join(folder, "entry.txt")
    with open(destination, "w", encoding="utf-8", newline="") as handle:
        handle.write(HOROSCOPE_LINE)
    os.chmod(destination, 0o644)


if __name__ == "__main__":
    write_horoscope()
