"""One Packet, One Genius Upgrade.

Writes exactly one sentence (max 180 characters) naming the single best
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl.

The upgrade is toasting the dry noodle block itself, the way cooks toast
orzo or fideo before simmering: the Maillard browning adds a nutty depth
no topping can, and simmering in half the water leaves a glossy broth
that clings instead of a thin, watery soup.
"""

import os

SENTENCE = (
    "Toast the dry noodle block in sesame oil until golden and nutty, "
    "then simmer it in half the water so the broth turns glossy and "
    "clings to every strand."
)


def main() -> None:
    text = SENTENCE.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
