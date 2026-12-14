"""Missed the 9 AM Call entry.

Writes one excuse line (114 characters, within the 1-120 gate) for
missing a 9 AM call to /output/entry.txt. Deterministic: no clock,
no randomness, no input, no network.
"""

import os

ENTRY = (
    "Sorry I missed the 9 AM call — I rehearsed my update 3 times "
    "in the shower, so my brain filed the call under done."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 120, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
