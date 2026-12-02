"""Name the Final Boss — entry program.

Writes one original final-boss name to <output>/entry.txt.

The name was invented for this entry: "The Last Verdict" — the final
encounter is a judgement, and the boss is the verdict itself: the last
word a world ever hears. Short, spoken aloud it lands like a gavel,
and a player remembers it days later.

Deterministic: the same bytes are written on every run.
Standard library only; no network, no randomness, no external files.
"""

import os

BOSS_NAME = "The Last Verdict"


def main() -> None:
    words = BOSS_NAME.split()
    encoded = BOSS_NAME.encode("utf-8")
    # Gate self-check: 1-3 words, 1-60 UTF-8 characters, not only whitespace.
    assert 1 <= len(words) <= 3, "boss name must be 1-3 words"
    assert 1 <= len(encoded) <= 60, "boss name must be 1-60 UTF-8 characters"
    assert BOSS_NAME.strip(), "boss name must not be only whitespace"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(BOSS_NAME)


if __name__ == "__main__":
    main()
