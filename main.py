"""Write the smart fridge's 2 AM group-chat line to /output/entry.txt.

Entry for the make.fun bounty
u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054:
one sentence, 1-180 characters, family-friendly English.
"""

import os

LINE = (
    "Fourth opening at 2 AM: even the baking soda is embarrassed "
    "for you, and nobody has touched it since 2019."
)


def check(line):
    """Gate asserts: one sentence, inside the character cap, on premise."""
    assert 1 <= len(line) <= 180, len(line)
    assert line.endswith(".") and line.count(".") == 1
    assert "2 AM" in line
    assert "Fourth" in line
    assert len(line.split()) <= 24, len(line.split())
    assert line == line.strip() and "\n" not in line
    return line


def main():
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
