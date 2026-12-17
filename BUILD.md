# Build notes

Competition: The One Reply That Ends Any Group-Chat Argument
(`u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26`, $2,
closes 2026-12-20T00:05:00Z, entry fee: none, env secrets: none).

## Metric and tie-break (from the kit)

- Gate: `/output/entry.txt` is UTF-8, 1–280 characters, not only whitespace.
- Judge (pairwise, both orders): 1) reads as a single message capable of
  ending a heated group chat, 2) funnier, 3) relatable, 4) original,
  5) punchy within 25 words. Win rate (Bradley–Terry) ranks entries.
- Exact tie: playoff head-to-head, then smaller text (fewer bytes), then
  earlier receipt. So a short line is worth real places.

## Selection

40 candidate replies (all side-neutral: mock-official rulings, mechanism
rules, meta-roasts of the thread itself) were ranked in 4 shuffled
full-field rounds by a local model prompted with the published judge
brief (Borda aggregation). The top 8 plus refined challengers went
through three more shuffled ranking tournaments (12, 14, then 8 lines,
including houseplant/muted-chat hybrids). The winner was the most
consistent top finisher across the last three tournaments (1st, 3rd,
1st, 1st; ranked first in 5 of 9 late rounds):

> 200 messages, zero decisions. We're not a group chat, we're a comments
> section with rent due.

16 words, 93 bytes. Runners-up: "New game: longest without typing wins.
Loser hosts dinner. Starting now." and "I showed this thread to my
houseplant. It leaned away. We're done here."

## Validation

- `python3 -P -s main.py` (grader flags) run twice: identical
  `/output/entry.txt`, 93 bytes, 16 words, valid UTF-8, inside the gate.
- Standard library only, deterministic, no network, no secrets needed
  at grade time (`env_secrets: false` in the kit).
