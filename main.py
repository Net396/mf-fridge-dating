"""Your Fridge Writes Your Dating Profile.

One line, at most 160 characters, written to entry.txt.
The line: the fridge's dating profile: height, shelves, temperature, and the expired-yogurt grudge.
"""
import os

TEXT = (
    "Six feet tall, three shelves, ice-cold at 4 degrees and loyal at 2 a.m. - just stop staring at the expired yogurt for three minutes and slamming me shut."
)


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 160, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
