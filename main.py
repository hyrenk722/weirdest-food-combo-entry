"""One-line defense of a strange food pairing, for make.fun.

Competition: Defend Your Weirdest Food Combo in One Line
Slug: u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870

Running this module writes the single defense line to entry.txt inside
the directory the grader hands over (or $MAKEFUN_OUTPUT_DIR when set).
The gate lives in validate(); check_gate() is the thin wrapper the
entrypoint calls, kept so the v1 call shape still reads the same.
"""

import os

DEFENSE = "Soy sauce on vanilla ice cream is umami doing overtime: the salt deepens the sweet the way a bass line deepens a song you thought you already knew."
MAX_LEN = 199
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def render():
    return DEFENSE


def validate(line):
    """Mirror the competition gate: one line of UTF-8 text, 1-199 chars."""
    if type(line) is not str:
        raise ValueError("entry must be a string, got %s" % type(line).__name__)
    if len(line) < 1 or len(line) > MAX_LEN:
        raise ValueError(
            "entry must be 1-%d characters, got %d" % (MAX_LEN, len(line))
        )
    if line.strip() == "":
        raise ValueError("entry must carry more than blank space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must stay on one line")
    line.encode("utf-8")
    return line


def check_gate(line):
    return validate(line)


def main():
    line = check_gate(render())
    os.makedirs(OUT_DIR, exist_ok=True)
    target = os.path.join(OUT_DIR, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    with open(target, "rb") as handle:
        saved = handle.read()
    if saved != line.encode("utf-8"):
        raise ValueError("saved bytes do not match the defense line")
    print("Wrote %d characters to %s" % (len(line), target))


if __name__ == "__main__":
    main()
