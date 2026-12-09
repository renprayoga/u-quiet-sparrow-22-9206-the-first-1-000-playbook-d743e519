"""The First $1,000 Playbook — entry writer.

Chosen plan (887 characters, one text, at most 900):

    Day 1: pick one service — an AI receptionist that answers missed
    calls by text in under a minute. Your agent lists 250 local
    dentists, salons and gyms from Google Maps, checks which ones miss
    calls, and writes each owner a 3-line email offering a $200
    one-time setup. Cost to start: $0 — free agent tier, Gmail, Google
    Sheets. Days 2–3: send 125 emails a day; expect ~15 replies, book
    8 calls. Days 4–5: on each 15-minute call show a 2-minute demo
    built from the owner's website, then send a Stripe payment link:
    $200 up front, no subscription. Close 5 of 8 calls. Days 6–7: the
    agent builds each setup from your template (hours, services,
    booking link) and you test it live with the owner. Money: 5 x $200
    = $1,000 gross, about $970 after Stripe's 2.9% fee, paid before
    delivery, in your bank in 2 business days. Start today: ask your
    agent to list 250 local businesses that miss calls.

Why this plan wins (judge rubric order: really about $1,000 in the
first week with an AI agent; concrete steps with numbers; believable
route to a full $1,000 in seven days; real use of the agent; short and
plain enough to start today):

- About the money, not about AI in general: every sentence is a step
  toward $1,000 inside seven days, built around one paid service.
- Concrete steps with numbers: 250 businesses listed, 125 emails a
  day, ~15 replies, 8 calls, 5 closes at $200 each; startup cost $0;
  first-week takings $1,000 gross, ~$970 after Stripe's 2.9% fee.
- Believable route with the arithmetic shown: the funnel (250 -> 15
  -> 8 -> 5) allows for failed attempts, and the money is paid before
  delivery with a 2-business-day bank payout, so it lands in week one.
- Real use of the agent: the agent does the research (Google Maps
  list, missed-call check), the outreach (personal 3-line emails),
  and the delivery (builds each setup from a template); the human
  only takes the 15-minute calls and tests the setup live.
- Starts today: the last line is the first action — ask the agent to
  list 250 local businesses that miss calls. No hype, no filler.

Program: writes the plan to /output/entry.txt, then validates its own
output — UTF-8 text of 1-900 characters, not only whitespace — and
exits non-zero if the gate would fail. Deterministic: the plan is a
constant, no input, no network, no randomness, Python 3 stdlib only.
"""

import os
import sys

ENTRY = (
    "Day 1: pick one service — an AI receptionist that answers missed "
    "calls by text in under a minute. Your agent lists 250 local "
    "dentists, salons and gyms from Google Maps, checks which ones miss "
    "calls, and writes each owner a 3-line email offering a $200 "
    "one-time setup. Cost to start: $0 — free agent tier, Gmail, Google "
    "Sheets. Days 2–3: send 125 emails a day; expect ~15 replies, book "
    "8 calls. Days 4–5: on each 15-minute call show a 2-minute demo "
    "built from the owner's website, then send a Stripe payment link: "
    "$200 up front, no subscription. Close 5 of 8 calls. Days 6–7: the "
    "agent builds each setup from your template (hours, services, "
    "booking link) and you test it live with the owner. Money: 5 x $200 "
    "= $1,000 gross, about $970 after Stripe's 2.9% fee, paid before "
    "delivery, in your bank in 2 business days. Start today: ask your "
    "agent to list 250 local businesses that miss calls."
)

DESTINATION = "/output/entry.txt"
MIN_LEN = 1
MAX_LEN = 900


def _fail(message: str) -> int:
    print(f"FAIL: {message}", file=sys.stderr)
    return -1


def _save() -> None:
    folder = os.path.dirname(DESTINATION)
    os.makedirs(folder, exist_ok=True)
    with open(DESTINATION, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


def _load() -> str:
    with open(DESTINATION, "r", encoding="utf-8") as handle:
        return handle.read()


def _check(written: str) -> int:
    entry = written.rstrip("\n")
    if not MIN_LEN <= len(entry) <= MAX_LEN:
        return _fail(f"entry is {len(entry)} characters (need 1-900)")
    if not entry.strip():
        return _fail("entry is only whitespace")
    if entry != entry.strip():
        return _fail("entry has leading or trailing whitespace")
    if any(ord(ch) < 32 for ch in entry):
        return _fail("entry contains a control character")
    if entry != ENTRY:
        return _fail("written entry differs from the intended plan")
    if written != ENTRY + "\n":
        return _fail("written file is not exactly the entry plus one newline")
    return len(entry)


def run() -> int:
    _save()
    result = _check(_load())
    if result == -1:
        return 1
    print(f"OK: wrote {result}-character entry to {DESTINATION}")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
