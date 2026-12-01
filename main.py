"""One-Line Language Roast -- replacement entry (round 3).

Entry: a single line, at most 160 characters, roasting ONE programming
language. The judge weighs, in order: (1) the language is clear from the
words alone, (2) funniest on first read, (3) freshest angle (not the oldest
joke about that language), (4) truest to what people who write the language
recognise, (5) tightest as one line, punch packed into the last few words.
Punching at the language beats punching at its users.

Three candidate variants (all written fresh for this round):

  Variant 1 -- COBOL (CHOSEN):
    "COBOL was declared dead in 1999, yet banks still pay six figures to
    anyone willing to read it without crying."

  Variant 2 -- Julia:
    "Julia runs as fast as C, reads as easy as Python, and has been used by
    the same twelve people since 2012."

  Variant 3 -- Bash:
    "Bash forgives nothing: one missing space turns your backup script into
    a deletion script."

Why Variant 1 wins, criterion by criterion:
  * Language clear: "COBOL" is the first word; no ambiguity.
  * Funniest: the twist is a reversal -- the language everyone buried now
    out-earns the living ones, and the laugh lands on "without crying".
  * Freshest: most COBOL jokes stop at "it's old". The angle here is not
    age but economics: the "dead" language pays a premium, which is a
    sharper, less recycled observation.
  * Truest: banks genuinely do pay six-figure salaries for COBOL
    maintainers, and reading legacy COBOL is famously painful -- both
    halves are recognisable on sight to anyone who has seen a bank core.
  * Tightest: one sentence, no setup padding, punch in the last two words.

Why the others lose:
  * Variant 2 (Julia) is funny, but "small community" jabs are a more
    common angle, and its punch depends on knowing Julia is niche.
  * Variant 3 (Bash) is the tightest and truest, but a judge may treat a
    shell as borderline "programming language", and its laugh is darker
    than funny on first read.

The program below writes exactly the chosen line to /output/entry.txt
(UTF-8, one line, well under the 160-character gate). It is fully
deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "COBOL was declared dead in 1999, yet banks still pay six figures "
    "to anyone willing to read it without crying."
)


def main() -> None:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    # Gate: 1-160 characters, not only whitespace, single line, UTF-8.
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY == ENTRY.strip(), "entry has leading/trailing whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
