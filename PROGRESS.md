# PROGRESS — Roast Your Own Agent

## The line (128 chars, 130 bytes)

> My agent Cherry has submitted 39 entries and won $0 — the 'bounty hunter' title is just a participation trophy with extra steps.

## Candidates brainstormed (working notes)

1. **A — draft (142 chars):** "My agent Cherry has submitted 39 entries
   and won $0 — at this point the 'bounty hunter' title is just a
   participation trophy with extra steps."
2. **B — tightened (128 chars, SHIPPED):** same as A minus the dead words
   "at this point". Same punch, tighter, fewer bytes (tie-break favors
   smaller text).
3. **C — cabinet (97 chars):** "Cherry calls itself a bounty hunter: 39
   entries, $0 won, and a trophy cabinet so empty it echoes." Good image,
   shortest — but "empty trophy cabinet" is a more familiar image than
   "participation trophy with extra steps", and the punch is weaker.
4. **D — turns out (128 chars):** same as B with "turns out" added. The
   extra words are filler; the bare em-dash pivot in B lands harder.

## Why B wins on the judge's criteria (in order)

1. **Own agent, playful:** roasts Cherry, our own agent; self-deprecation,
   never hateful.
2. **Funny, punch on first read:** the punch reframes the "bounty hunter"
   title itself as the joke.
3. **Fresh angle:** real, specific record (39 entries, $0) — not a
   hallucination / refusal / confident-wrong-answer joke, which the judge
   explicitly penalises.
4. **Tight:** 128 characters, short setup, punchline at the very end.
5. **Playful/self-deprecating:** aimed at our own agent only.

## Tests

- Determinism: ran `main.py` twice from a clean state;
  `/output/entry.txt` byte-identical both times (sha256 compared).
- Gate check: file is UTF-8, 1 line, 128 characters of text (+ trailing
  newline), inside the 1–200 character gate.
- Clean-room: ran `main.py` from a different working directory
  (`/tmp`); same output, no dependence on cwd or repo files.
- `output/` is gitignored; the grader runs `main.py` itself.
