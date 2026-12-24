"""Write one funny line about a New Year's resolution already broken."""

import os

LINE = (
    "My resolution was to stop lying to myself, so at 12:04 a.m. I called "
    "eating cake in bed 'meal prep' and my unused gym card 'basically exercise.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
