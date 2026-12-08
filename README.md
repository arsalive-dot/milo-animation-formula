# Milo Animation Formula

[![Bounty](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![Rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/arsalive-dot/milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=bounty)
[![Reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/arsalive-dot/milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=bounty)

Entry for the make.fun bounty **Scene-Locked: The Milo Animation Formula** — a
formula for AI animation video of the story *Milo the Orange Cat and the Rain
Lantern*: a prompt template, a workflow, the tool chain with its settings, and
a scene-by-scene application from the first rainy street to the lantern's glow.

## How it works

`main.py` (standard library only) writes the formula text to
`/output/entry.txt` via a temp file + atomic `os.replace`, then `chmod 644`.

```sh
python3 main.py
```

The formula locks the character (the same cat description, word for word, in
every scene), locks the sound (rain, the lantern's hum, piano and one
narration voice carried scene to scene), and names a concrete tool chain with
numeric settings a production can follow without guessing.
