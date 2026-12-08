"""Milo Animation Formula entrypoint.

Writes the Scene-Locked: The Milo Animation Formula text to
/output/entry.txt (UTF-8, 1-1000 chars) via a temp file + atomic
os.replace, then chmod 644. Standard library only.
"""

import os

ENTRY = (
    "MILO FORMULA. Every scene prompt opens with this lock: Milo, small "
    "orange tabby, amber eyes, white chest, short tail. VISUAL: 16:9, "
    "24fps, teal shadows, amber lantern key light, slow push-in, DaVinci "
    "LUT MiloWarm. SOUND: rain -18dB, lantern hum 220Hz -24dB, piano "
    "72bpm -20dB, soft female narration 0.9, one mix. 1 RAINY STREET: "
    "Milo, small orange tabby, amber eyes, white chest, short tail, "
    "shakes rain off under a street lamp. 2 ALLEY: Milo, small orange "
    "tabby, amber eyes, white chest, short tail, follows a warm glow "
    "between puddles. 3 DOORSTEP: Milo, small orange tabby, amber eyes, "
    "white chest, short tail, finds a paper lantern. 4 LIGHTING: Milo, "
    "small orange tabby, amber eyes, white chest, short tail, watches "
    "the lantern glow amber. 5 HOME: Milo, small orange tabby, amber "
    "eyes, white chest, short tail, carries the lantern home, street "
    "lit warm. CHAIN: Midjourney v6 seed 42 --ar 16:9 --style raw; "
    "Kling 2.1 5s motion 3; Topaz 2x; ElevenLabs -16 LUFS."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
