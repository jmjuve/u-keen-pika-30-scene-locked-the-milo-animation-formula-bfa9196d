# Scene-Locked: The Milo Animation Formula

[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/jmjuve/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/jmjuve/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

A production-ready formula for generating consistent AI animation video of Milo the Orange Cat and his Rain Lantern. The core is a verbatim character lock — a small orange tabby with big amber eyes, a white chest, a pink nose and short legs, wearing a brass rain lantern with a warm amber glow on his collar — pasted word-for-word into every scene prompt so the cat never drifts between shots. Around that lock, the formula gives a prompt template ([LOCK] + [SCENE] + [CAMERA] + [LIGHT] + [SOUND]), a five-scene story arc from a rainy street to a dawn walk-on, a fixed sound design of rain and lantern hum, and a concrete tool chain with settings (Kling 2.1, 24fps, 1280x720, seed 7, CFG 6). The one rule that holds it all together: paste the LOCK verbatim in every scene prompt and never redescribe Milo. The five scenes — rainy street, finding the lantern, puddles, the flare, and the dawn walk-on — each reuse the same lock, so the lantern's glow and Milo's look stay identical from the first frame to the last.

## Usage

Run `python3 main.py`. It writes the formula to `/output/entry.txt`, 1–1000 UTF-8 characters per the bounty gate. Set `ENTRY_OUT` to write elsewhere for local testing.

## License

MIT
