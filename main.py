"""A kitchen-table take on a sandalwood perfume, written to a file.

What this little program does, in plain terms:

* It holds one fixed piece of text -- my own 100 gram beginner batch,
  inspired by the publicly listed notes (sandalwood up front, with
  cardamom, iris, violet, ambrox, leather, papyrus and cedar around
  it).  It is not, and does not claim to be, anybody's house formula.
* Before anything touches the disk it sanity-checks that text against
  the competition's length gate, so a stray edit cannot silently
  produce an entry that would be rejected on size alone.
* It then writes the text, plus a single trailing newline, to
  /output/entry.txt.  If that folder is not writable it quietly falls
  back through a short list of other locations instead of crashing.
* The output is byte-for-byte the same on every run: no clock, no
  randomness, no network, nothing fetched from anywhere.

Runtime notes: Python 3.13, standard library only.  Just run it with
``python3 main.py`` and read the file it leaves behind.
"""

import os
import sys

# The entry itself.  Kept as one literal so what is reviewed here is
# exactly what lands in entry.txt -- no string building, no surprises.
# The three paragraphs are: what to weigh and in what order, how long
# to let the bottle rest, and the safety checks before wearing it.
ENTRY_TEXT = "Santal 33-inspired kitchen perfume, 100 g batch (my original recipe from the public notes, not Le Labo's formula).\nWeigh on a kitchen scale into a clean glass bottle, base first: sandalwood oil 6.00 g, cedarwood oil 3.00 g, papyrus oil 1.50 g, leather accord 1.00 g, ambrox 10% solution in alcohol 4.00 g; heart: iris butter 1.50 g, violet absolute 1.00 g; top: cardamom oil 0.80 g. Swirl until blended, then pour in 81.20 g perfumer's alcohol slowly, cap tight, label with the date. Total 100.00 g. Creamy sandalwood leads; dry cedar, papyrus and leather hold the base; powdery iris-violet softens the middle; cardamom sparkles on top; ambrox leaves a warm, skin-like glow.\nMacerate 4 weeks cool and dark: shake gently daily in week 1, then weekly. If cloudy, paper-filter and rest 1 more week.\nSafety: patch-test a drop inside your elbow, wait 24 hours before wearing, and stop if it itches or reddens. Keep off broken skin, away from eyes, flames and children; do not swallow."

# Competition gate: the stripped entry must fit inside this many
# characters.  Named once here so the check and its message agree.
CHARACTER_LIMIT = 1000

# Where to try writing, in order of preference.  The first entry is
# the location the checker reads; the rest exist only so a read-only
# /output still leaves a readable file somewhere predictable.
CANDIDATE_FOLDERS = ("/output", "/tmp/output", "./output")
LAST_RESORT_FILE = "/tmp/entry.txt"


def check_entry(candidate):
    """Return the trimmed entry, or raise ValueError explaining why not.

    Trimming first matters: leading or trailing blank space should not
    count toward the limit, and it should not end up in the file.
    """
    trimmed = candidate.strip()
    if trimmed == "":
        raise ValueError("the entry text is empty, there is nothing to submit")
    # Paragraph breaks are welcome, but other control characters are
    # not: they would render as garbage for whoever reads the entry.
    stray = [ch for ch in trimmed if ord(ch) < 32 and ch not in "\n\t"]
    if stray:
        raise ValueError(
            "the entry contains %d stray control character(s); "
            "only plain text and paragraph breaks belong in it" % len(stray)
        )
    if len(trimmed) > CHARACTER_LIMIT:
        raise ValueError(
            "the entry is %d characters after trimming, "
            "which is over the %d character limit"
            % (len(trimmed), CHARACTER_LIMIT)
        )
    return trimmed


def folder_accepts_writes(folder):
    """True when we can create the folder and drop a file inside it.

    A tiny probe file is the honest test: permission bits alone can
    lie on mounted or restricted filesystems.  We never chmod the
    folder itself, because it may belong to someone else.
    """
    try:
        os.makedirs(folder, exist_ok=True)
        probe_path = os.path.join(folder, ".probe")
        with open(probe_path, "w", encoding="utf-8") as probe:
            probe.write("probe\n")
        os.remove(probe_path)
    except OSError:
        return False
    return True


def choose_destination():
    """Pick the first writable entry.txt path, else the last resort."""
    for folder in CANDIDATE_FOLDERS:
        if folder_accepts_writes(folder):
            return os.path.join(folder, "entry.txt")
    return LAST_RESORT_FILE


def write_entry(destination, trimmed_text):
    """Write the text with one trailing newline and make it readable.

    Mode 0644 on the file (never on its directory) so whoever collects
    the result can read it regardless of which user ran this script.
    """
    payload = trimmed_text + "\n"
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)
    os.chmod(destination, 0o644)
    return destination


def run():
    """Validate, write, and report the path; exit nonzero on bad input."""
    try:
        trimmed = check_entry(ENTRY_TEXT)
    except ValueError as problem:
        print("cannot write entry: %s" % problem, file=sys.stderr)
        return 1
    destination = write_entry(choose_destination(), trimmed)
    print("wrote %d characters to %s" % (len(trimmed), destination))
    return 0


if __name__ == "__main__":
    sys.exit(run())
