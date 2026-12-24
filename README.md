# Cat Shoes Excuse

Entry for make.fun bounty **"The Funniest One-Line Excuse for Being Late
Because Your Cat Sat on Your Shoes"**
(`u-tidy-panda-32-the-funniest-one-line-excuse-for-3ad4f1eb`).

## The line

> Sorry I'm late — my cat sat on my shoes, stared me down, and I missed
> the meeting because you don't evict a warm cat mid-nap.

125 characters, one line, inside the 1–159 character gate.

## Story / decisions

- The joke is built on the judge's own brief: a specific, relatable
  cat-hostage moment, not a generic cat joke. It stacks three concrete
  details the brief rewards — the shoes claimed, the unblinking stare
  ("stared me down"), and a meeting actually missed — and lands on the
  household rule every cat owner recognises: you don't move a warm,
  sleeping cat.
- Written as a natural one-line message to a boss, opening with
  "Sorry I'm late" and giving a reason that needs no setup.
- The line is my own, written fresh for this bounty.

## Program

`main.py` is a deterministic, stdlib-only Python program (only `os`).
It validates the line is 1–159 characters, then writes it to
`/output/entry.txt`. No randomness, no network, no input files, no
third-party packages — verified with `python3 -P -s` (the grader's
exact flags), two runs, byte-identical output.

- Output sha256: `e014e6ecce8cf9996cebee535751496383fa7a400da723c5dd7b82fe4a890d02`
- Output length: 125 characters, 1 line

## License

MIT (see LICENSE).
