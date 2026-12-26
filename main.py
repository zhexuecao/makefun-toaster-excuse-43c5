"""Write the toaster's one-line excuse to the entry file."""

import os

LINE = (
    "Three years on setting six, frozen sourdough, and a crumb tray "
    "you've never emptied — I didn't burn breakfast, I resigned in smoke."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
