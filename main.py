"""Smart fridge group-chat line for the fourth 2 AM door opening."""

import os

LINE = (
    "Family, that's my fourth opening at 2:07, and Dad's in my glow "
    "eating cold meatloaf with a coffee stirrer like the forks unionized."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
