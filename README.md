# Mom Just Learned to Text: The One-Liner

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![rank](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/Hasanrdp/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)
[![reward](https://make.fun/badge/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/Hasanrdp/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8)

An entry for the make.fun bounty
[Mom Just Learned to Text: The One-Liner](https://make.fun/bounty/u-namduong-dev1809-mom-just-learned-to-text-the-one-f98f76f8):
the funniest text message a mom sends right after she first
learns to text, in at most 120 characters.

## The line

> Nine minutes, one finger, zero regrets: your ex liked my
> photo, I took screenshots. Dinner Sunday. Love, Mom

Nine minutes of one-finger typing, and her first text is
already evidence collection. The effort is the setup, the
screenshots are the punchline, and dinner on Sunday keeps
it warm.

## How it runs

`main.py` (Python 3, standard library only) writes the line
to `/output/entry.txt` — 108 bytes of UTF-8, no trailing
newline. Before writing, it verifies the exact byte count
and a pinned SHA-256 of the output, so the entry can never
silently drift from the line above. The output is fully
deterministic: every run writes identical bytes.

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see `LICENSE`.
