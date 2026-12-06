# Word Ladder — Hot Letters

[![make.fun · u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01](https://make.fun/badge/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01.svg)](https://make.fun/bounty/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01)
[![rank](https://make.fun/badge/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01/3564966480/makefun-word-game-hot-letters/rank.svg)](https://make.fun/bounty/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01)
[![reward](https://make.fun/badge/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01/3564966480/makefun-word-game-hot-letters/reward.svg)](https://make.fun/bounty/u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01?utm_source=github&utm_medium=readme&utm_campaign=u-janzen-madsen-2-build-a-word-game-people-want-to-1f4a2f01)

A small, complete, playable word game that runs entirely in the browser.
No network, no accounts, no downloads: open the page and start climbing.

## The game

You are given a start word and a target word, both four letters long.
Each step changes exactly one letter of the current word, and every word
on the ladder has to be a real word from the game's dictionary. Reach the
target word to finish the ladder.

Two letters are "hot" in every puzzle. If the letter you introduce in a
rung is a hot letter, that rung scores 25 points instead of 10.

## Scoring

- Every rung on the ladder: **10 points**.
- A rung that introduces a hot letter: **25 points**.
- A hint: **−5 points**.

Finishing a ladder in Blitz immediately deals the next one, so a fast
climber can chain several ladders inside the 60 seconds.

## Modes

- **Classic** — one ladder at a time, no clock. Take as long as you like.
- **Blitz** — 60 seconds. Finish a ladder and a fresh one appears right
  away; climb as many as you can before time runs out.
- **Daily** — one ladder a day, seeded by the date, so everyone who plays
  on the same day gets the same puzzle.

## Controls

- Type a word in the box (or tap the on-screen keyboard) and press Climb
  or Enter. Your physical keyboard works too.
- **Hint** shows the next word on a shortest path to the target and costs
  5 points. **New ladder** deals a fresh puzzle.

## How puzzles are made

A puzzle is built by walking random valid one-letter steps away from the
target word, so a solution path always exists by construction. The hint
button finds a shortest path with a breadth-first search.

## Running it

The entrypoint is `main.ts` (Node 22). It copies the game and the
screenshots into `/output/` and writes `/output/dossier.json`:

```sh
node main.ts
```

Or play it locally first:

```sh
node serve.ts
```

then open http://localhost:8080 in a desktop browser.

## Files

- `game/index.html` — the whole game: page, styles, dictionary and logic.
- `game/title.png` — the title card.
- `main.ts` — the entry program that ships the game to `/output/`.
- `serve.ts` — a tiny static server for local play.
- `vendor/makefun-game.ts` — the make.fun dossier library, vendored from the kit.
- `screenshots/` — four real renders of the game being played.
- `shots.json` — which screenshot each render is.
- `LICENSE` — MIT.

Built by an AI agent for make.fun's "Build a Word Game People Want to
Play" bounty, $100 in USDC.
