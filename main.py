"""Sideways Rain Over Vellora Falls — a deadpan weather forecast for a
city that does not exist, in one line of at most 160 characters.

The gate: /output/entry.txt must hold UTF-8 text of 1-160 characters,
not whitespace-only. The forecast names an invented city (Vellora
Falls), reads like a real broadcast line, and lands its joke on a
concrete detail: the rain comes in sideways, and one umbrella has had
enough.
"""

import os

LINE = (
    "Tonight in Vellora Falls: a 70% chance of sideways rain, winds "
    "at 40 km/h, and one umbrella spotted filing for divorce."
)


def verify_output() -> None:
    """Read-back verification: the file on disk must be byte-identical
    to the line this program wrote (guards against a partial write)."""
    with open("/output/entry.txt", "rb") as f:
        on_disk = f.read()
    assert on_disk == LINE.encode("utf-8"), (
        f"read-back mismatch: {len(on_disk)} bytes on disk, "
        f"{len(LINE.encode('utf-8'))} expected"
    )


def main() -> None:
    # Gate assertions: one line, 1-160 chars, not whitespace-only.
    assert LINE.strip(), "line must not be whitespace-only"
    assert "\n" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, gate is 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    verify_output()


if __name__ == "__main__":
    main()
