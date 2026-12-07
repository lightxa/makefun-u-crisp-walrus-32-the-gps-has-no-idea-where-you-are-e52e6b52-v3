"""Variant 3 repair for 'The GPS Has No Idea Where You Are'.

The entry is one joke line spoken by a GPS unit to a driver who is
completely lost. The angle of this variant is the GPS openly admitting
it is lost too, staying chirpy about it, and quietly asking the driver
for help while pretending that was the plan all along.

The program writes exactly that one line to /output/entry.txt. It uses
only the Python standard library, is fully deterministic, and makes no
network calls.
"""

import os

OUTPUT_PATH = "/output/entry.txt"


def gps_line() -> str:
    """Build the single GPS joke line from its three spoken parts."""
    parts = [
        "Quick update: I am lost too, but I have decided to stay cheerful ",
        "about it. Keep driving straight, and if you see a sign, wave. ",
        "I will pretend I knew it all along.",
    ]
    return "".join(parts)


def prepare_output(path: str) -> None:
    """Create the output directory if it does not exist yet."""
    os.makedirs(os.path.dirname(path), exist_ok=True)


def check_line(line: str) -> str:
    """Make sure the line passes the competition gate before writing."""
    if not 1 <= len(line) <= 200:
        raise ValueError("entry line must be 1 to 200 characters")
    if not line.strip():
        raise ValueError("entry line must not be only whitespace")
    return line


def write_entry() -> None:
    """Write the single joke line to the output path."""
    line = check_line(gps_line())
    prepare_output(OUTPUT_PATH)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
