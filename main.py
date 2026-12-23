"""One-line McDonald's-style cheeseburger recipe (155 characters).

Writes the single recipe line to /output/entry.txt.
"""

import os

# Recipe text, kept as one line when written out.
LINE = (
    "Toast soft plain bun; smash 45g beef patty thin, salt, sear 90s/side, "
    "melt 1 American cheese slice atop, add 2 pickle chips, diced onion, "
    "ketchup, mustard."
)


def main():
    # Ensure the output directory exists before writing.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
