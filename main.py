"""One Line, One Excuse — entry program.

Writes a single funny sentence excusing a game studio's delayed game to
entry.txt in the output directory. Stdlib only, fully deterministic.
"""

import os

# The entry: one sentence, 140 characters, excusing the delay of a game
# studio's biggest game. A real apology voice that quietly falls apart.
ENTRY = (
    "We delayed the game again because our lead designer married an NPC "
    "and is currently on honeymoon inside the level he was supposed to finish."
)


def main():
    # The output directory comes from the environment so the grader can
    # point the entry wherever its sandbox expects it; /output is the
    # default the competition names.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY
    if not (1 <= len(text) <= 200):
        raise SystemExit(
            "entry must be 1-200 characters, got %d" % len(text)
        )
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    # Write directly to the final destination; no temp or staging files.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
