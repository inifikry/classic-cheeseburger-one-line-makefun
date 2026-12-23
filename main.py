"""One-line McDonald's-style cheeseburger recipe (155 characters)."""

import os

LINE = (
    "Toast soft plain bun; smash 45g beef patty thin, salt, sear 90s/side, "
    "melt 1 American cheese slice atop, add 2 pickle chips, diced onion, "
    "ketchup, mustard."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
