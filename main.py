"""One-star review of Planet Earth.

Writes a single line (1-159 chars) to /output/entry.txt.
Standard library only, fully deterministic.
"""

import os

REVIEW = (
    "\u2605\u2606\u2606\u2606\u2606 Advertised as paradise. Heating stuck on full blast, "
    "basement flooding, neighbours at war, and the landlord "
    "hasn't answered in 2,000 years."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
