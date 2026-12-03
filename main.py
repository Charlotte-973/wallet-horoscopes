#!/usr/bin/env python3
"""Entry for the make.fun bounty "Wallet Horoscopes for Next Week".

Writes one horoscope line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Deterministic: the same bytes on every run. No clock reads, no randomness,
no network, Python 3 standard library only.
"""
import os

LINE = "Next week, you'll check your wallet at 3am: your only winner is the gas fee that ate your sale."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
