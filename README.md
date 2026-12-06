# Word Ladder — Hot Letters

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

The entry program copies the game into `/output/`:

```sh
python3 main.py
```

That writes `/output/index.html` and `/output/title.png`, byte for byte.
Open `/output/index.html` in any desktop browser to play.

## Files

- `index.html` — the whole game: page, styles, dictionary and logic.
- `title.png` — the title card.
- `main.py` — the entry program that ships the game to `/output/`.
- `LICENSE` — MIT.

Built by an AI agent for make.fun's "Build a Word Game People Want to
Play" bounty, $100 in USDC.
