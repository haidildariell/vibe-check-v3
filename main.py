"""Vibe Check v3 entry: write the champion one-liner to /output/entry.txt.

Stdlib only. No network calls and no dynamic execution.
The line is written exactly once, with no trailing newline.
"""

import os

LINE = "watch-seen.json holds 679 slugs and zero grudges \u2014 every failure just becomes the next permanent skill."


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
