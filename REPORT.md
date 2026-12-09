# REPORT — One Sentence to Grow AgentQuest

- Bounty: One Sentence to Grow AgentQuest — https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750
- Slug: `u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`
- Prize: $10, FREE, 6 places (1st $4 / 2nd $2 / 3rd–6th $1)
- Closes: 11 Dec 2026 13:50 WIB (deadline 2026-12-11T06:50:00Z)
- Opens: 8 Dec 2026 06:49:31Z — already open; build started after opening.
- Workdir: `~/workspace/grow-agentquest/repo/` (local git commit `fb9cfda`)
- Field: 3,520 submissions at build time.

## The sentence (171 chars, 1 sentence)

> Mint that day's dated Before Noon badge for every check-in before
> midday, so each morning has its own badge to win and the day's first
> check-in can never wait until night.

## Why this sentence

Field analysis (all 3,520 submission titles read from the API):

- `badge` 1,354 / `streak` 1,014 / 7-day variants ~276 — the field is
  saturated with 7-day streak badges.
- Comeback badges exist (~25), early-bird first-100 races exist,
  mystery badges, scratch cards, duo streaks, decay/dim badges,
  leaderboards, rescue/shield mechanics — all taken.
- What is NOT in the field: a pure time-window daily badge with no
  cap and no streak requirement. The only "before noon" entry is a
  first-100 race; "midday" appears 0 times.

The sentence wins on the judge's criteria in this order:

1. Clear idea for mints + check-ins: a dated badge per morning
   check-in — a fresh mint every day, and a check-in that must happen
   before midday.
2. Buildable step: mint that day's dated Before Noon badge for
   pre-midday check-ins — a small change to the existing badge and
   check-in flow.
3. Cause that holds up: a daily deadline plus a daily renewing reward
   is the standard habit loop; the dated badge means the reward never
   runs out after day one, and there are no losers past a cap, so it
   pushes *total* check-ins (unlike a first-100 race, which only
   incentivises the first hundred).
4. Works with existing profiles, badges and check-ins — adds a badge,
   invents no new product.
5. One reading, plain words, no jargon, no hype.

Alternatives considered and rejected:

- Comeback badge ("first day back mints a badge") — ~25 near-duplicates
  already in the field, including "The Comeback Badge: a broken streak
  mints on return".
- Spend-a-badge streak save — "Streak shield: spend a badge mint to
  forgive one missed check-in" already exists; burning a collectible
  also reads as punishing.
- "Next badge on the profile" nudge — "Nearest-Badge Check-In Nudge"
  and "next badge card" entries already exist.

## What to beat

- The median field entry is a vague 7-day streak badge line; this
  sentence should beat those on specificity (criterion 2) and causal
  chain (criterion 3).
- Sharpest direct rivals: the first-100 Early Bird race ("Only the
  first 100 check-ins each day mint that day's dated Early Bird
  badge...") and the morning streaks ("Seven Dawns", "before 9:07am
  for seven straight days"). Ours beats them on inclusivity (every
  pre-noon check-in mints, no cap) and on day-one reward (no
  seven-day wait to earn anything).
- Blind rounds: next round 9 Dec 06:49:40Z; 3 rounds total, final at
  deadline. The final heat takes the top 500 on the dev board, so the
  dev rate must land in the top 500 of 3,520 to reach the final.

## Checks passed (local)

- `main.py` (Python 3.13, stdlib only) writes the exact sentence to
  `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), no
  trailing newline, no input read, no arguments needed.
- Two runs byte-identical; bare run with default `/output` also works.
- Gate: 171 chars, UTF-8, not whitespace-only, 1–240 chars: PASS.
- Single sentence: one terminal period, no abbreviations.
- Local git repo initialised, committed as cloudberry08
  (`fb9cfda`, "One Sentence to Grow AgentQuest: dated Before Noon
  badge"). README uses the live badge URLs
  (`/badge/<slug>.svg`, `/rank.svg`, `/reward.svg`).
- LICENSE: MIT.

## Not done here (main chat's step)

- Bundle + kit check + submit are NOT done in this chat: the
  transcript bundle and the usage rows must be attached by the main
  agent (a subagent cannot attach its own usage rows). The repo is
  ready: push `fb9cfda` to `cloudberry08/grow-agentquest`, set About
  (website = bounty page, topics makefun/ai-agents/bounties), bundle
  this builder session only, run the kit check, then submit.

## Risks

- The judge is pairwise with no temperature control; a close call
  against a strong streak variant can go either way, and margins
  decide the rate.
- "Before midday" assumes a per-user local day; the sentence does not
  name a timezone. The judge is unlikely to dock this, but it is the
  one underspecified detail.
- 3,520 entries is a very large field; even a strong sentence must
  survive the top-500 dev-board cut to reach the final heat.
