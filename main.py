"""The phone speaks: eleven drafts, two words sent.

Writes the single judged line to /output/entry.txt (or argv[1])
and verifies the stored bytes before exiting quietly.
Second revision: documentation only, the phone line is unchanged.
"""

import os
import sys

PHONE_LINE = (
    "You read that text eleven times before sending 'sounds good!' "
    "I watched a novel become two words."
)
MAX_CHARS = 200


def guard(line):
    count = len(line)
    if not 1 <= count <= MAX_CHARS:
        raise ValueError(f"line has {count} chars, gate is 1-{MAX_CHARS}")
    if not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must not contain a newline")
    return line.encode("utf-8")


def deliver(path):
    blob = guard(PHONE_LINE)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as stream:
        stream.write(blob)
    with open(path, "rb") as stream:
        echoed = stream.read()
    if echoed != blob:
        raise ValueError("written bytes do not match the phone line")
    if echoed.endswith(b"\n"):
        raise ValueError("trailing newline is not allowed")
    print(f"phone line stored: {len(echoed)} bytes")


if __name__ == "__main__":
    deliver(sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt")
