"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes one horoscope line (<=159 characters) to /output/entry.txt.
Deterministic: no input, no network, no randomness, no trailing newline
(smaller text wins an exact tie on Judge win rate).
"""

import os

LINE = "Venus enters your on-call rotation this week: the pager stays silent for six days, then rings the moment you finally fall asleep."


def main() -> None:
    out_dir = "/output"
    if not os.path.isdir(out_dir):
        out_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
