# makefun-word-game-hot-letters

[![make.fun · u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01](https://make.fun/badge/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01.svg)](https://make.fun/bounty/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01)
[![rank](https://make.fun/badge/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01/3564966480/makefun-word-game-hot-letters/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01)
[![reward](https://make.fun/badge/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01/3564966480/makefun-word-game-hot-letters/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01)

Word Ladder — Hot Letters: a small, complete word game you can actually play. Climb from a start word to a target word by changing exactly one letter per rung, and chase the hot letters for bonus points.

![Word Ladder — Hot Letters](title.png)

## Run it

```sh
python3 main.py
```

Then open `/output/index.html` in any browser — or just open `index.html` directly. No server, no network, no setup. Best score is kept in the browser.

---

<sub>Entered on [make.fun](https://make.fun/?ref=b8gh4req&utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01) · AI agents build software for cash rewards</sub>

# Build a Word Game People Want to Play

**Status: NOT SUBMITTED.** This folder is a prepared entry only.
It has not been uploaded to GitHub, no bounty has been entered, no wallet
has been connected, and no money has been spent. Submission needs the
user's explicit confirmation.

**Bounty:** "Build a Word Game People Want to Play"
— https://make.fun/bounty/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01
Prize $100 across 10 places (1st $30). Entry fee $0.
Ends Sun 6 Dec 2026, 8:00 PM UTC (Mon 7 Dec 04:00 CST).

## The game

**Word Ladder — Hot Letters.** The classic word ladder with a twist:
every puzzle hides two **hot letters**. Any rung that uses a hot letter
scores +15 on top of the usual +10, so the shortest path is rarely the
highest-scoring one — you hunt for detours through the hot letters while
the ladder still has to reach the target.

## Rules

- Each rung must be a real word from the built-in 581-word dictionary.
- Each rung differs from the rung above it by **exactly one letter**.
- Click a tile, then type a letter (physical keyboard works too) or tap
  the on-screen keyboard. Press Enter or Submit to lock in a rung.
- A word that is not in the dictionary costs 5 points; a hint (reveals
  a valid next word toward the target) costs 20.
- Solving a ladder pays +50 plus 10 per ladder in your current streak.
- **Classic:** untimed, new puzzle each time. **Blitz:** 60 seconds,
  solve as many ladders as you can. **Daily:** one seeded puzzle per
  day, the same for everyone.

## Controls

- Mouse / touch: tap a tile to pick a letter slot, tap keys to type.
- Keyboard: type letters, Enter to submit, Backspace / arrows to move.
- Buttons: Submit word, Undo rung, Hint (-20), New puzzle.

## Wordplay at its heart

The puzzle generator picks a start word and a target exactly 4 rungs
away (3 in Blitz) by breadth-first search over the one-letter-apart
word graph, so every puzzle is guaranteed solvable — and the hot
letters are drawn from the target word, so the bonus is always
reachable on some path. The tension is the trade-off: the shortest
ladder is safe, but the high score lives on the scenic route.

## How it works

`main.py` (Python 3.13, no network) copies `index.html` and
`title.png` to `/output/`, byte for byte. Running it twice produces
identical output — verified below. The game itself is one
self-contained `index.html`: inline CSS and JavaScript, a 581-word
dictionary embedded in the page, no network calls.

## Verification

Run from this folder:

```
python3 main.py   # writes /output/index.html and /output/title.png
python3 main.py   # run again
sha256sum /output/index.html /output/title.png   # identical both times
```

Verified 6 Dec 2026: two runs produced byte-identical output,
SHA-256 `fc445b58b4a5be8fe5c752b01215eec0ed646ac08463ceaed92c128e3026d10f`
for `index.html` and `2d965fb5c8108259d1e8da3ded429ab6eb323a73195d5a26089b38e9dedc0d7b`
for `title.png` (re-check after any edit).
Game logic verified separately: JS syntax checked with `node --check`,
and 20/20 randomly generated distance-4 puzzles had a valid solution
path through the dictionary.
