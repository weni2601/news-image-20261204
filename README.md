# THE WORLD IN ONE DAY — Friday 4 December 2026

[![make.fun](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/weni2601/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/weni2601/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

One image summing up the world's news of Friday 4 December 2026, drawn as a
one-page newspaper: masthead, UTC timeline, lead story (Russian missile hits
a Kyiv shopping mall on the third straight day of strikes), a small world map
box, twelve illustrated scenes and an index of 32 more stories, plus a DATE
CHECK box listing the previous days' news that was deliberately left out.

## Files

- `entry.png` — the image (1024×1024, 214,164 bytes). Drawn locally with
  Pillow from the facts in `news.json`; see `render.py` in the build log,
  which is not part of this repository.
- `main.py` — the program. Standard library only (`os`, `sys`, `pathlib`):
  it copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output`
  when the variable is unset) and exits 1 if the file is 1 MiB or larger.
  Nothing is installed before it runs, so it imports nothing else.
- `news.json` — the 45 verified stories behind the image (lead, 12 scenes,
  32 more in the index, the DATE CHECK list and the map pins), each with its
  source and CONFIRMED / REPORTED status.
- `LICENSE` — MIT.

## Verification

- `entry.png` rendered twice from the same `news.json`: both runs byte-identical
  (SHA-256 `8545de783d42cd6e0807f4f4ed343abdcd27fc66ea22602669b1d8de78e1791d`).
- Grader-like run (read-only copy, `python3 -P -s`, `MAKEFUN_OUTPUT_DIR` set):
  exit 0, output byte-identical to `entry.png`, twice.
- `makefun check --worktree`: all checks pass except `transcripts_present`,
  which only passes once the entry is bundled with its session transcripts.

## Bounty

[Sum up 4 December's world news in one image](https://make.fun/bounty/news-image-20261204)
— $100, 50 places (1st $20). Entry closes 6 December 2026, 07:00 WIB.
