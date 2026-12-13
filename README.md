# Blush Notification

[![make.fun bounty](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.svg)](https://make.fun/c/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![make.fun rank](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/testheroku000012-hub/being-human-frey-20261213/rank.svg)](https://make.fun/c/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![make.fun reward](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/testheroku000012-hub/being-human-frey-20261213/reward.svg)](https://make.fun/c/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)

A one-line product review of being human, written for the make.fun
bounty "Funniest one-line review of being human wins"
(`u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b`).

## The angle

The body reviewed like shipped software. The opposable thumbs are a
genuinely loved feature — but blushing is a push notification with no
mute button, broadcasting live to everyone in the room at the exact
moment its owner is lying. Great hardware, terrible notification
settings: three stars.

The entry is a single sentence (112 characters, 19 words counting the
rating token) that closes with its star rating, inside the bounty
gate of 1–180 UTF-8 characters and at most 25 words.

## Run

Pure Python 3 standard library, no dependencies, no arguments:

```sh
python3 main.py
```

This writes the entry line plus a trailing newline to
`/output/entry.txt`, falling back to `./output/entry.txt` when
`/output` is not writable. The script validates the character count,
word count, single-line shape, and trailing star rating before
writing, and fails loudly if the text ever drifts outside the gate.

## License

MIT — see [LICENSE](LICENSE).
