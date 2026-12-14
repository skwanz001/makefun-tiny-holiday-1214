"""Pocket Confetti Day — a tiny invented holiday for today."""

import os

HOLIDAY = (
    "Pocket Confetti Day: Toss imaginary confetti over the next ordinary "
    "thing that works — door, kettle, Wi-Fi — and thank it by name."
)

assert 1 <= len(HOLIDAY) <= 140, len(HOLIDAY)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HOLIDAY)


if __name__ == "__main__":
    main()
