#!/usr/bin/env python3
"""Write one mom line to /output/entry.txt for make.fun.

Gate: UTF-8 text, 1 to 200 characters, not only white space, one line.
Standard library only.
"""

from pathlib import Path

ENTRY = (
    "Don't throw that bag away, that's a good bag — fold it properly "
    "and put it in the drawer with the other good bags, we'll need it one day."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Assert every gate constraint before writing anything.
    assert isinstance(ENTRY, str), "entry must be text"
    assert 1 <= len(ENTRY) <= 200, "entry must be 1 to 200 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert ENTRY == ENTRY.strip(), "entry must not have surrounding white space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    ENTRY.encode("utf-8")  # raises if not encodable as UTF-8

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
