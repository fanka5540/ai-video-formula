"""Contest entry for "Best AI Video Formula for Animation" (v2).

A compact, repeatable formula for AI animation video, at most 1000
characters, rebuilt around three passes: sheet, seed-frame, stitch.
It names the prompt template, the locked settings and the new tool
chain (FLUX.1 LoRA stills, Kling 2.1, Cartesia voice, DaVinci grade),
and applies itself scene by scene to the bounty's Milo story.
Writes the entry text to /output/entry.txt (UTF-8, ending with a newline).
"""

from pathlib import Path

FORMULA_TEXT = "THE THREE-PASS FORMULA. TEMPLATE: '[BLOCK pasted verbatim] + [action] + [place] + [light change] + Pixar-style 3D, soft warm light, 9:16'. BLOCK: 'MILO: small orange tabby, big green eyes, blue knitted scarf'. PASS 1 SHEET: train a FLUX.1 LoRA on a six-view Milo sheet; use it for every still. PASS 2 SEED-FRAME: one FLUX.1 Pro still per scene, seed 2027 locked; Kling 2.1 image-to-video, 5 s, creativity 0.35, camera locked or one slow push-in. PASS 3 STITCH: each clip's last frame opens the next clip; one DaVinci Resolve grade; export 1080x1920, 24 fps. SOUND LOCK: one Cartesia voice ID for every Milo meow; one rain loop and one Suno piano track under all scenes, piano at -16 dB. SCENE 1: block + 'walks in gentle rain, lantern unlit, wet street'. SCENE 2: block + 'lantern glows warm gold, rain turns to sparkles'. SCENE 3: block + 'shares the light with friends under one umbrella'. CARRY-OVER: LoRA, block, seed, scarf, rain loop and piano never change; only action and light lines move."
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 1000
REQUIRED_SECTIONS = ("TEMPLATE", "PASS 1", "PASS 2", "PASS 3", "SOUND LOCK", "CARRY-OVER")


def render_entry():
    # The brief caps the formula at 1000 characters and asks for the
    # template, the workflow, the sound lock and the carry-over by name.
    assert len(FORMULA_TEXT) <= MAX_CHARS, "formula exceeds the 1000-character cap"
    for section in REQUIRED_SECTIONS:
        assert section in FORMULA_TEXT, f"missing section: {section}"
    assert FORMULA_TEXT.count("SCENE ") == 3, "apply the formula to all three scenes"
    return FORMULA_TEXT + "\n"


def main():
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(render_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()
