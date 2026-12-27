"""Write the fridge's one-line complaint to /output/entry.txt."""

import os

# Why it works: a specific, recognisable Monday ritual (buying spinach with
# good intentions, then ordering takeout all week) lands on a double meaning
# in the final word -- both the spinach and the intentions wilt.
LINE = (
    "Every Monday you fill me with spinach and good intentions, then order "
    "takeout all week and act shocked when both of them wilt."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
