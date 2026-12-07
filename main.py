#!/usr/bin/env python3
"""Write the competition artifact -- one line of Python -- to the output dir.

The text is kept in entry.txt beside this script and copied as raw bytes, so
every run emits identical bytes with no newline or encoding translation.
"""
import os
import pathlib

SOURCE = pathlib.Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    data = SOURCE.read_bytes()
    text = data.decode("utf-8")  # gate: UTF-8, 1-500 chars, not only whitespace
    assert text.strip() and len(text) <= 500, len(text)
    assert text.count("\n") == 1 and text.endswith("\n"), "one line of Python"
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
