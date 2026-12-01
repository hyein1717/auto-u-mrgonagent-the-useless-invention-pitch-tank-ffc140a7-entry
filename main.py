"""The Useless Invention Pitch Tank — entry program.

Writes one single-line pitch (<=200 characters) for a completely useless
everyday invention to /output/entry.txt. Deterministic, stdlib-only.
"""

import os

# The pitch: one named made-up object (the WakeUp Pillow), one ordinary job
# it does worse than nothing (watching you sleep, then waking you to check),
# spoken deadpan to the investor, closing on its strongest beat.
PITCH = (
    "Investors, meet the WakeUp Pillow: it watches you fall asleep, then "
    "shakes you awake at 3 a.m. to ask if you're sleeping well \u2014 it has "
    "already cost me $4,000 and one marriage."
)


def main():
    text = PITCH
    assert 1 <= len(text) <= 200, f"pitch is {len(text)} chars, must be 1-200"
    assert text.strip() == text, "pitch must not start/end with whitespace"
    assert "\n" not in text, "pitch must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
