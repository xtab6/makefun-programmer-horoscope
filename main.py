"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes one horoscope line (<=159 characters) to /output/entry.txt.
Deterministic: no input, no network, no randomness, no trailing newline
(smaller text wins an exact tie on Judge win rate).
"""

import os

LINE = "Venus enters your on-call rotation this week: the pager stays silent for six days, then rings the moment you finally fall asleep."


def main() -> None:
    # Gate: the horoscope must be a single line, 1-159 chars, no trailing
    # newline, valid UTF-8. Fail loudly instead of writing a bad entry.
    encoded = LINE.encode("utf-8")
    if not (1 <= len(LINE) <= 159):
        raise ValueError(f"entry length {len(LINE)} out of range 1-159")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if encoded.decode("utf-8") != LINE:
        raise ValueError("entry is not valid UTF-8")
    out_dir = "/output"
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read-back: what landed on disk must equal the entry exactly.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != LINE:
            raise ValueError("entry.txt does not match LINE")


if __name__ == "__main__":
    main()
