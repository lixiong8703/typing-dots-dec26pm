"""Write the typing-dots one-liner to /output/entry.txt.

The sandbox gives this program no network and one job: leave a
single UTF-8 text file behind. The line itself is authored in
line.py; this module guards the 140-character limit from the brief
before anything is written.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from line import MAX_CHARS, THOUGHT


def guard(line):
    """Fail loudly rather than submit an entry the gate would void."""
    problems = []
    if not line.strip():
        problems.append("line is blank")
    if len(line) > MAX_CHARS:
        problems.append(f"{len(line)} characters exceeds {MAX_CHARS}")
    if line.count("\n"):
        problems.append("line contains a newline")
    if "dots" not in line.lower():
        problems.append("line never mentions the typing dots")
    if problems:
        raise SystemExit("invalid entry: " + "; ".join(problems))
    return line


def main():
    line = guard(THOUGHT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(line)
    print(f"entry written ({len(line)}/{MAX_CHARS} characters)")


if __name__ == "__main__":
    main()
