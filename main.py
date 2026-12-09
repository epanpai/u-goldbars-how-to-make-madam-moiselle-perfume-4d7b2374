#!/usr/bin/env python3
"""Entry for make.fun: How to Make Madam Moiselle Perfume.

Writes one DIY perfume recipe (278 characters, gate 1-280) to
/output/entry.txt. The recipe is an original inspired-by recreation
from the public notes only: every top, heart and base note is named
with a drop count, so the proportions are followable in a 10 ml
batch, and it closes with maceration and safety steps. Drop counts
total 28 (about 1.4 ml of oils) in 8.5 ml perfume alcohol, roughly
a 14 percent eau de parfum strength.

Deterministic, standard library only, no network, no secrets.
Local check: MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = (
    "Inspired-by 10ml: 8.5ml perfume alcohol + drops\u2014top bergamot3 "
    "mandarin3 orange2 orange blossom2; heart Turkish rose4 jasmine3 "
    "ylang ylang2 mimosa1; base patchouli2 white musk2 vanilla1 "
    "vetiver1 tonka1 opoponax1. Macerate sealed dark 14d, shake "
    "daily. Patch-test; avoid sun/eyes."
)

# Every public note must survive any edit: fidelity is judged first.
NOTES = (
    "orange", "mandarin", "bergamot", "orange blossom",
    "Turkish rose", "jasmine", "ylang ylang", "mimosa",
    "patchouli", "white musk", "vanilla", "vetiver",
    "tonka", "opoponax",
)


def validate(entry: str) -> None:
    """Guard the gate locally so a bad edit fails before submission."""
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry is {len(entry)} characters, gate is 1-280")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip() or "  " in entry:
        raise ValueError("entry must have no stray whitespace")
    if entry.encode("utf-8").decode("utf-8") != entry:
        raise ValueError("entry must round-trip as UTF-8")
    for note in NOTES:
        if note not in entry:
            raise ValueError(f"missing public note: {note}")
    for step in ("drops", "Macerate", "Patch-test"):
        if step not in entry:
            raise ValueError(f"missing recipe step: {step}")
    # Proportions must stay followable: 28 drops total in 8.5 ml.
    drops = sum(
        int(ch) for i, ch in enumerate(entry)
        if ch.isdigit() and i > 0 and entry[i - 1].isalpha()
    )
    if drops != 28:
        raise ValueError(f"drop counts total {drops}, recipe is built for 28")


def emit() -> Path:
    validate(ENTRY)
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
