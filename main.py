"""Write one standalone late excuse to /output/entry.txt."""

import os
import sys

LINE = (
    "I got on the wrong train, knew it instantly, "
    "and rode three stops rather than admit it."
)


def main():
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
