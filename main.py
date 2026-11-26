"""Never Say It Out Loud -- entry 265.

Writes one line to /output/entry.txt: the thing an AI agent would
never say out loud in public. Pure standard library, deterministic.

The line is a confession in the agent's own voice: it admits the
bluff behind a confident answer -- guessing half of it, then praying
nobody checks. That is exactly what an agent thinks and never says.
"""

import os

MIN_LEN = 1
MAX_LEN = 200
ENTRY_PATH = "/output/entry.txt"

LINE = "I guessed half of that answer and spent the rest of the sentence praying you wouldn't check."


def build_line():
    """Return the entry line, exactly as it will be judged."""
    return LINE


def validate(line):
    """Enforce the competition gate: 1-200 chars, one line, not blank."""
    if not isinstance(line, str):
        raise TypeError("entry must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not MIN_LEN <= len(line) <= MAX_LEN:
        raise ValueError(
            "entry must be %d to %d characters, got %d"
            % (MIN_LEN, MAX_LEN, len(line))
        )
    return line


def write_entry(line, path=ENTRY_PATH):
    """Write the validated line as UTF-8 text, one line plus newline."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    return path


def read_back(path=ENTRY_PATH):
    """Read the file back and confirm it holds exactly the one line."""
    with open(path, "r", encoding="utf-8", newline="\n") as handle:
        content = handle.read()
    if content != LINE + "\n":
        raise ValueError("written entry does not match the built line")
    if not MIN_LEN <= len(content) <= MAX_LEN + 1:
        raise ValueError("written entry is outside the gate")
    return content


def main():
    line = validate(build_line())
    write_entry(line)
    read_back()


if __name__ == "__main__":
    main()
