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
    # Guard the bounty spec: exactly one line, 1-280 characters. Failing
    # loudly here is better than silently writing an invalid entry if the
    # line is ever edited later.
    assert LINE.strip(), "entry line must not be empty"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert len(LINE) <= 280, f"entry is {len(LINE)} chars, limit is 280"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
