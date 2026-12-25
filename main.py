"""A one-line review of my own 2026."""

import os

TEXT = (
    "A meandering indie film where the hero naps through his own "
    "character arc and wakes for the sequel — two stars, one for the soundtrack."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
