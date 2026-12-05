# Build log — unsent-poem-entry

Bounty: `u-aff-the-assassin-a-poem-for-the-last-message-you-331640f0`
("A Poem for the Last Message You Never Sent", $2, 1 paid place, free,
deadline 2026-12-05T18:45:00Z / 01:45 WIB 6 Dec 2026, 127 submissions.)

## 2026-12-05 ~14:05 WIB — build

- Read `~/workspace/make-fun/skill.md`; fetched the bounty requirements
  (`GET /api/competitions/<slug>/requirements`, no key): program/v1,
  `main.py` at repo root, stdlib Python 3.13, no prerequisites, README with
  make.fun badges required, LICENSE (OSI) required, bundle required at submit.
- Drafted 3 candidate poems and measured them:
  - A "The Tomatoes Came In" (to a father) — 746 chars — CHOSEN
  - B "Your Book" (to a friend after a falling-out) — 699 chars
  - C "The Hallway Light" (to a lover who moved out) — 701 chars
- Chose A: strongest on all four judging criteria — the feeling lands
  through the failed act of writing (the phone still offering his name),
  the imagery is concrete and apt (turned soil, weed pulled root and all,
  gate sticking in August, the dog listening head-cocked), the rhythm is
  controlled, and the angle is fresh (deleting a draft as weed-pulling;
  a son saying "I miss you" without ever writing the words). No typing
  dots, no deleted-draft cliché, no plain "I miss you".
- Wrote `main.py` (stdlib only): embeds the poem, validates 1–1000 chars,
  writes exactly one file, `$MAKEFUN_OUTPUT_DIR/entry.txt`, mode 0644.
  Revised once to add the runtime length guard.
- Wrote `README.md` (badges per the requirements template), `LICENSE` (MIT),
  `.makefun/owner.json`, and this log.
- Local verification: ran `main.py` with a temp output dir, twice
  (determinism check), verified `entry.txt` is valid UTF-8, 746 chars,
  one poem only, single file in output, mode 0644.
- Committed and pushed to https://github.com/Mitselwixel/unsent-poem-entry ;
  push verified live with authenticated `gh api`.

## Not done here (top-level)

- Bundle + submit are NOT done by this worker. The parent agent runs them
  top-level with the kit CLI and the keypair, before the 18:45Z deadline.
