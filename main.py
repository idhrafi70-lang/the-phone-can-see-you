#!/usr/bin/env python3
"""Entry for make.fun bounty "The Funniest Thing Your Phone Would Say".

Writes one deterministic line, in the phone's own voice, to
/output/entry.txt (or to a path given as the first argument, for local
verification). The gate requires UTF-8 text of 1 to 200 characters that
is not only white space; this program validates its own output against
that gate and byte-verifies the file it wrote before exiting.
"""

import sys
from pathlib import Path

LINE = (
    "You type 'HAHAHA' with a completely straight face. "
    "I'm six inches away. I can see you."
)

DEFAULT_OUTPUT = Path("/output/entry.txt")


def validate(text: str) -> bytes:
    """Return the UTF-8 bytes of text if it passes the gate, else raise."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"gate: need 1-200 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("gate: text must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("gate: entry must be one line")
    payload = text.encode("utf-8")  # raises if not encodable as UTF-8
    # No trailing newline: the file is exactly the line, byte for byte,
    # so two runs are identical and the judged text is unambiguous.
    if payload.decode("utf-8") != text:
        raise ValueError("gate: UTF-8 round-trip changed the text")
    return payload


def main(argv: list[str]) -> int:
    output = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUTPUT
    payload = validate(LINE)

    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(payload)

    # Byte-verify: what is on disk must be exactly the validated payload,
    # and must decode back to the same line.
    on_disk = output.read_bytes()
    if on_disk != payload:
        raise RuntimeError(
            f"byte-verify failed: wrote {len(payload)} bytes, "
            f"read back {len(on_disk)} bytes that differ"
        )
    if on_disk.decode("utf-8") != LINE:
        raise RuntimeError("byte-verify failed: round-trip text differs")

    print(f"wrote {len(payload)} bytes ({len(LINE)} chars) to {output}")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
