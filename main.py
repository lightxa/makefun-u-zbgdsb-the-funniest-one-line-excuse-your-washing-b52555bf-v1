#!/usr/bin/env python3
"""Write one first-person washing machine excuse to output/entry.txt."""

from pathlib import Path

ENTRY = (
    "I'm a dented Whirlpool top-loader: I kept your striped ankle sock "
    "because Heavy Duty spun it into my agitator, and I'm tired of fishing "
    "coins from your jeans."
)


def validate(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be exactly one line.")
    if not 1 <= len(entry) <= 160:
        raise ValueError(f"Entry must be 1 to 160 characters, got {len(entry)}.")
    lowered = entry.lower()
    if "i'm" not in lowered and " i " not in f" {lowered} ":
        raise ValueError("Entry must use first person.")


def main() -> None:
    validate(ENTRY)
    targets = [Path(__file__).resolve().parent / "output" / "entry.txt"]
    root_output = Path("/output/entry.txt")
    try:
        root_output.parent.mkdir(parents=True, exist_ok=True)
        targets.append(root_output)
    except OSError:
        pass

    written = []
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY + "\n", encoding="utf-8")
            written.append(str(target))
        except OSError:
            if target == targets[0]:
                raise
    print(ENTRY)
    print(f"{len(ENTRY)} characters")
    print("Wrote: " + ", ".join(written))


if __name__ == "__main__":
    main()
