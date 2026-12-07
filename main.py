"""Entry for 'The GPS Has No Idea Where You Are' (variant 3).

Writes exactly one joke line, in the voice of a GPS unit speaking to a
driver who is completely lost, to /output/entry.txt. Pure stdlib,
deterministic, no network.

The angle here is different from variant 1's cornfield directions: the
GPS openly admits it is lost too, stays chirpy about it, and quietly
asks the driver for help while pretending that was the plan all along.
"""

import os

LINE = (
    "Quick update: I am lost too, but I have decided to stay cheerful "
    "about it. Keep driving straight, and if you see a sign, wave. "
    "I will pretend I knew it all along."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry line must be 1-200 characters"
    assert LINE.strip(), "entry line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
