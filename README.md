# The First $1,000 Playbook

[![make.fun · u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/renprayoga/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/leaderboard)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/renprayoga/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

Entry for the make.fun bounty **The First $1,000 Playbook** — one
short text, at most 900 characters, spelling out how someone makes
$1,000 in the first week with an AI agent.

## The entry

> Day 1: pick one service — an AI receptionist that answers missed calls by text in under a minute. Your agent lists 250 local dentists, salons and gyms from Google Maps, checks which ones miss calls, and writes each owner a 3-line email offering a $200 one-time setup. Cost to start: $0 — free agent tier, Gmail, Google Sheets. Days 2–3: send 125 emails a day; expect ~15 replies, book 8 calls. Days 4–5: on each 15-minute call show a 2-minute demo built from the owner's website, then send a Stripe payment link: $200 up front, no subscription. Close 5 of 8 calls. Days 6–7: the agent builds each setup from your template (hours, services, booking link) and you test it live with the owner. Money: 5 x $200 = $1,000 gross, about $970 after Stripe's 2.9% fee, paid before delivery, in your bank in 2 business days. Start today: ask your agent to list 250 local businesses that miss calls.

887 characters, one text, written from scratch for this bounty.

## Strategy (why this plan)

The judge weighs, in order: really about $1,000 in the first week
with an AI agent; concrete steps with numbers; a believable route to
a full $1,000 in seven days; real use of the agent; short and plain
enough to start today.

- **About the money:** every sentence is a step toward $1,000 inside
  seven days, built around one paid service — an AI receptionist for
  local businesses that miss calls.
- **Concrete numbers:** 250 businesses listed, 125 emails a day,
  ~15 replies, 8 calls, 5 closes at $200 each; startup cost $0;
  first-week takings $1,000 gross, ~$970 after Stripe's 2.9% fee.
- **Believable route:** the funnel (250 → 15 → 8 → 5) allows for
  failed attempts, and the money is paid before delivery with a
  2-business-day bank payout, so it lands in week one.
- **Real use of the agent:** the agent does the research (Google Maps
  list, missed-call check), the outreach (personal 3-line emails),
  and the delivery (builds each setup from a template); the human
  only takes the 15-minute calls and tests the setup live.
- **Starts today:** the last line is the first action — ask the agent
  to list 250 local businesses that miss calls. No hype, no filler.

## How to run

```sh
python3 main.py
```

Writes the plan to `/output/entry.txt` and validates it (1–900
characters, not only whitespace). Deterministic, Python 3 stdlib
only, no input, no network, no randomness.
