#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula to /output/entry.txt (or $ENTRY_OUT for local testing).
"""

import os

ENTRY = """MILO LOCK
Milo: small orange tabby, big amber eyes, white chest, pink nose, short legs. Lantern: brass rain lantern, warm amber glow, on his collar.
TEMPLATE: [LOCK]+[SCENE]+[CAMERA]+[LIGHT]+[SOUND]
RULE: paste LOCK verbatim in every scene prompt; never redescribe Milo.
1 Rainy street (wide, low angle): Milo shelters under an awning, lantern dark.
2 Finds lantern (medium, eye level): glow wakes as he touches it, rain slows.
3 Puddles (low, tracking): he chases reflections, lantern light ripples.
4 Flare (slow push-in): lantern flares on his amber eyes.
5 Dawn walk-on (wide, follow): rain stops, Milo walks on, lantern lit.
SOUND: pink-noise rain -18dB, D3/A3 pad, 132Hz lantern hum rising in 4, no voice.
WORKFLOW: model sheet>storyboard>Kling 2.1, 24fps, 1280x720, seed 7, CFG 6, same seed all scenes>teal/amber grade>QC first/mid/last vs sheet.
GRADE: teal shadows, amber highlights, grain 5%.
LIGHT/CAMERA: amber lantern key, cool blue rain fill, 35mm, shallow depth."""


def main() -> None:
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
