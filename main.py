"""Entry for make.fun: Name a Tiny Holiday for Today.

Writes the holiday to /output/entry.txt (gate: 140 characters).

Why this line: a tiny holiday must be celebratable today with
things already in the house, and everyone owns a mug. Holding it
with both hands is the ritual, the window is the venue, and one
full minute is the whole ceremony. Letting that count as plans is
the charm — the holiday gives permission for the pause people
were already stealing. Name plus celebration, inside the gate.
"""
import os

LINE = "National Warm Mug Day: hold your drink with both hands, look out a window for one full minute, and let that count as plans."
# Gate from the competition rules: entry.txt, 1-140 characters.
GATE = 140


def write_entry(line, out_dir):
    """Check length, then write the holiday line."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > GATE:
        raise ValueError("line is over the 140-character gate")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8") as out:
        out.write(text)
    return destination


def main():
    write_entry(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
