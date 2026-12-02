"""Entry for make.fun's "Name the Final Boss".

Writes one boss name to /output/entry.txt: "The Hollow Choir".

Why this name: a final boss should sound like the last thing you
hear. A choir is many voices at once -- scale, not a single monster --
and "hollow" makes it empty, hungry, wrong. Three words, spoken aloud
it lands like a title card: heavy consonants, a rhythm you can repeat
days later. It hints at power without explaining it, and it is not a
blend of familiar fantasy name parts (no Dark/Void/Shadow King).

Standard library only; deterministic: the same name every run.
"""

import os

NAME = "The Hollow Choir"

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # Gate: /output/entry.txt is UTF-8 text of 1..60 characters,
    # not only white space. Judge brief: one to three words.
    words = NAME.split()
    assert 1 <= len(words) <= 3, NAME
    assert 1 <= len(NAME) <= 60 and NAME.strip(), NAME
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(NAME + "\n")
    # Round-trip validation: read the file back and re-check the gate
    # on what was actually written, not just on the constant.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == NAME + "\n", repr(written)
    assert 1 <= len(written.strip()) <= 60 and written.strip(), repr(written)
    assert 1 <= len(written.strip().split()) <= 3, repr(written)


if __name__ == "__main__":
    main()
