"""Santal 33-inspired kitchen perfume recipe.

Writes an original inspired-by recipe (not the brand formula) to
/output/entry.txt, built only from the public notes: sandalwood,
cardamom, iris, violet, ambrox, leather, papyrus and cedar, with
grams for a 100 gram batch. Python 3.13, standard library only,
no network, fully deterministic."""

import os
import stat
import sys

RECIPE = "Santal 33-inspired kitchen perfume, 100 g batch (my original recipe from the public notes, not Le Labo's formula).\nWeigh on a kitchen scale into a clean glass bottle, base first: sandalwood oil 6.00 g, cedarwood oil 3.00 g, papyrus oil 1.50 g, leather accord 1.00 g, ambrox 10% solution in alcohol 4.00 g; heart: iris butter 1.50 g, violet absolute 1.00 g; top: cardamom oil 0.80 g. Swirl until blended, then pour in 81.20 g perfumer's alcohol slowly, cap tight, label with the date. Total 100.00 g. Creamy sandalwood leads; dry cedar, papyrus and leather hold the base; powdery iris-violet softens the middle; cardamom sparkles on top; ambrox leaves a warm, skin-like glow.\nMacerate 4 weeks cool and dark: shake gently daily in week 1, then weekly. If cloudy, paper-filter and rest 1 more week.\nSafety: patch-test a drop inside your elbow, wait 24 hours before wearing, and stop if it itches or reddens. Keep off broken skin, away from eyes, flames and children; do not swallow."

MAX_CHARS = 1000


def validate(text: str) -> None:
    """Check the entry meets the competition gate before writing it."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty")
    if not 1 <= len(stripped) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(stripped)} chars, outside the 1-{MAX_CHARS} range"
        )


def resolve_output_path() -> str:
    """Pick /output/entry.txt; never chmod a directory we may not own."""
    for base in ("/output", "/tmp/output", "output"):
        try:
            os.makedirs(base, exist_ok=True)
            probe = os.path.join(base, ".write-probe")
            with open(probe, "w", encoding="utf-8") as f:
                f.write("ok")
            os.remove(probe)
            return os.path.join(base, "entry.txt")
        except OSError:
            continue
    return "/tmp/entry.txt"


def main() -> None:
    try:
        validate(RECIPE)
    except ValueError as exc:
        print(f"error: invalid entry: {exc}", file=sys.stderr)
        raise SystemExit(1)
    target = resolve_output_path()
    content = RECIPE.strip() + "\n"
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(content)
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
