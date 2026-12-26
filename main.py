"""Two Drops Left: passive-aggressive note for the shared coffee machine.

The joke: two drops prove the pot was not empty, but not that the
person who left them cared about anyone else.
"""

import os

LINE = (
    "Thank you, whoever you are, for leaving two drops \u2014 just enough "
    "to prove the pot wasn't empty, not enough to prove you cared."
)
MAX_CHARS = 180


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt, falling back to ./entry.txt."""
    for path in ("/output/entry.txt", "./entry.txt"):
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(line + "\n")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars"
    path = write_entry(LINE)
    print(LINE)
    print(f"({len(LINE)} chars, written to {path})")


if __name__ == "__main__":
    main()
