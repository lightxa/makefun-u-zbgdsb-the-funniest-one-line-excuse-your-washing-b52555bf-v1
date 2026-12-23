#!/usr/bin/env python3
"""One-line washing machine excuse entry.

Deterministic, standard library only. Validates the entry before writing it.
"""

from pathlib import Path

ENTRY = (
    "I'm a dented Whirlpool top-loader: I kept your striped ankle sock "
    "because Heavy Duty spun it into my agitator, and I'm tired of "
    "fishing coins from your jeans."
)
MAX_CHARS = 160


def validate(entry: str) -> None:
    if "\n" in entry or "\r" in entry or "\t" in entry:
        raise ValueError("entry must be exactly one line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1..{MAX_CHARS} chars, got {len(entry)}")
    lowered = entry.lower()
    first_person = ("i'm", " i ", " my ")
    if not any(marker in lowered for marker in first_person):
        raise ValueError("entry must be first person")
    if "sock" not in lowered:
        raise ValueError("entry must mention a sock")
    machine_markers = ("whirlpool", "top-loader", "agitator", "heavy duty")
    if not any(marker in lowered for marker in machine_markers):
        raise ValueError("entry must identify the washing machine")


def write_entry(entry: str) -> list[Path]:
    written: list[Path] = []
    local = Path(__file__).resolve().parent / "output" / "entry.txt"
    local.parent.mkdir(parents=True, exist_ok=True)
    local.write_text(entry + "\n", encoding="utf-8")
    written.append(local)

    shared = Path("/output/entry.txt")
    try:
        shared.parent.mkdir(parents=True, exist_ok=True)
        shared.write_text(entry + "\n", encoding="utf-8")
        written.append(shared)
    except OSError:
        pass
    return written


def main() -> int:
    validate(ENTRY)
    write_entry(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
