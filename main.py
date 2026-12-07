"""The GPS Has No Idea Where You Are — v2 entry.

Writes one joke line, in the voice of a GPS unit speaking to a driver
who is completely lost, to /output/entry.txt.
"""

import os

LINE = "Your destination is on your right, just past the hedge and underneath the tractor \u2014 trust me, I drew this map myself this morning."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
