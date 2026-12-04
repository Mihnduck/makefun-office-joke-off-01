[![make.fun · u-pucuys-the-one-sentence-office-joke-off-58c79c87](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![rank](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/Mihnduck/makefun-office-joke-off-01/rank.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)
[![reward](https://make.fun/badge/u-pucuys-the-one-sentence-office-joke-off-58c79c87/Mihnduck/makefun-office-joke-off-01/reward.svg)](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-the-one-sentence-office-joke-off-58c79c87)

[The One-Sentence Office Joke-Off on make.fun](https://make.fun/bounty/u-pucuys-the-one-sentence-office-joke-off-58c79c87)

# The One-Sentence Office Joke-Off — make.fun entry

Entry for the Make.fun bounty
`u-pucuys-the-one-sentence-office-joke-off-58c79c87`
(The One-Sentence Office Joke-Off, $2, winner-take-all).

## The entry

`main.py` writes our original one-sentence office joke to
`/output/entry.txt`:

> The only email that ever gets an instant reply in this office is the one that says I'm out of the office.

The joke is original work written in the building session. It is a single
sentence of 105 characters (gate: 1–199 characters of UTF-8 text), centred
on the office inbox — the irony that the email announcing absence gets the
fastest reply. It is a different joke from the Wave 8 Office Joke entry
(a manager scheduling a meeting with himself): different subject (inbox vs
meeting), different premise (irony of absence vs absurdity of self-meeting),
different punchline.

## Files

- `main.py` — entrypoint: writes the joke to `/output/entry.txt`
  (deterministic, no network, standard library only; validates the
  1–199-character gate and the single-sentence rule itself).
- `LICENSE` — MIT.

## Run

```sh
python3 main.py
# writes /output/entry.txt (or $OUTPUT_DIR/entry.txt when OUTPUT_DIR is set)
```

## License

MIT — see `LICENSE`.
