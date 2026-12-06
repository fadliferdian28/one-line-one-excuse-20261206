# Strategy — One Line, One Excuse

Clone: /home/hatch/workspace/makefun/u-gendhis-one-line-one-excuse-cf344000/work/repo-v1

## The brief
One funny sentence, at most 200 characters, excusing a game studio that delayed
its biggest game again. Judged pairwise by a comedy-editor judge, most important
first: (1) it IS one funny sentence excusing the delay; (2) the joke lands —
unexpected, specific, pushed one absurd step further; (3) fresh — no stock
polish/bugs/difficult-year excuses unless turned inside out; (4) one clean
sentence with natural rhythm; (5) voice of a real studio statement quietly
falling apart.

## Candidates (all my own lines, scored honestly)

1. "We delayed the game again because our lead designer married an NPC and is
   currently on honeymoon inside the level he was supposed to finish."
   (140 chars) — On-topic: yes. Lands: the marriage is unexpected, the
   honeymoon *inside the unfinished level* is the absurd extra step. Fresh:
   nobody's stock excuse involves an NPC wedding. Rhythm: clean, one breath.
   Voice: opens like a real apology post, collapses into farce. STRONGEST.

2. "Launch is delayed: the game's final boss unionised, and negotiations are
   ongoing." (82 chars) — Punchy and clean, but the union gag is a familiar
   trope; it smiles rather than landing a real laugh. Weaker than 1.

3. "The game is delayed because the final boss filed for overtime, and legally
   we cannot ship without him." (105 chars) — Specific and funny, but the
   legalistic twist is the same family as 2, and the punchline arrives early
   and then explains itself.

4. "We are delaying the game because the dragon ate the source code, and our
   backup dragon is on parental leave." (110 chars) — Absurd and specific,
   but the dragon is a stock fantasy prop; the joke leans on the creature,
   not on the studio falling apart.

5. "The game is delayed again because our hero keeps escaping into other
   games, and HR says we cannot force him back." (108 chars) — Good
   specificity, but "character escapes the game" is a well-worn joke shape.

6. "We delayed the game because the horse you ride in the opening level filed
   a formal complaint about the script." (106 chars) — Funny and specific,
   but the punchline is the complaint itself; it does not escalate.

7. "Our biggest game is delayed because the protagonist refuses to leave his
   house until we fix his dialogue, and frankly, we agree with him."
   (139 chars) — The studio-agrees-with-him turn is charming, but it reads
   more like a shrug than a collapse; the laugh is gentle.

8. "We delayed the game because the only copy of the final level is on a
   floppy disk the office dog ate in 2019, and we only just noticed."
   (127 chars) — The delayed discovery is a nice beat, but it is long, the
   rhythm sags in the middle, and "dog ate my homework" is a stock shape.

## Winner
Candidate 1. It is the only line that hits all five criteria at once: a real
studio apology voice ("We delayed the game again because..."), an unexpected
and specific reason (a designer marrying an NPC), pushed one absurd step
further (honeymooning *inside the level he was supposed to finish*), fresh
(no polish, no bugs, no difficult year), and one clean sentence a person
would actually repeat to a friend.

## Entry
"We delayed the game again because our lead designer married an NPC and is currently on honeymoon inside the level he was supposed to finish."
140 characters, one sentence, UTF-8 plain text.

## Verification notes
- The entry line is stored as a single literal string constant in main.py; no
  randomness, no network, no generation. Two runs must produce byte-identical
  entry.txt files.
- main.py reads the output directory from MAKEFUN_OUTPUT_DIR (default
  /output) and writes entry.txt directly to its final path — no temp files,
  no staging files, no dotfiles in the output directory, and it never
  deletes the output directory itself.
- Char count is checked by the program itself before writing: if the line
  ever fell outside 1–200 characters the run would fail loudly instead of
  handing in an invalid entry.
