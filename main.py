"""Write the sleeping-through-the-alarm excuse to /output/entry.txt.

The joke treats an alarm ring like a phone call and applies the
triage rule everyone actually lives by: a real emergency calls
again. One ring, correctly ignored.
"""

import os

# Revised wording: admitting "I heard" makes the lie brazen, and
# "ring once" bridges ring -> call so the last word lands.
LINE = (
    "Sorry, I heard the 6:30 alarm ring once, and I only get up "
    "for emergencies that call twice."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def check(line):
    """Refuse anything the sealed gate would refuse."""
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate is 1-140")
    if not line.strip():
        raise ValueError("entry is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")  # raises if it cannot be UTF-8 text
    return line


def main():
    line = check(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
