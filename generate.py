"""Contest entry for "Best AI Video Formula for Animation".

A compact, repeatable formula for AI animation video, at most 1000
characters: a prompt template, a five-step workflow, one tool chain,
and fixed settings that lock the character, the sound and the look.
Writes the entry text to /output/entry.txt (UTF-8, ending with a newline).
"""

import os

LINE = "LOCK-IT-FIRST FORMULA. TEMPLATE: '[NAME], [look], [fixed outfit], [action], [place], [camera], flat 2D anime, cel shading, same face as reference'. WORKFLOW: 1) character sheet first (front/side/back, 3 expressions); 2) one approved still per scene; 3) image-to-video from stills; 4) voice lines made once per character; 5) edit, one grade, export. TOOLS: Midjourney v6.1, Runway Gen-4, ElevenLabs, CapCut. SETTINGS: seed 4177 fixed throughout; stills 16:9; video 1080p, 24fps, motion strength 5, camera locked or slow push-in only. CHARACTER LOCK: the same sheet is attached to every prompt and the outfit sentence pasted word-for-word. SOUND LOCK: one ElevenLabs voice ID per character, all lines; SFX from one Pixabay library; one music track under all scenes at -18 dB. SCENE 1: 'MIO, 16, red hoodie, waves goodbye, station platform, slow push-in' plus sheet and seed. SCENE 2: 'MIO, 16, red hoodie, runs with a letter, same platform at dusk, tracking shot', same sheet, seed and voice."
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, LINE)


if __name__ == "__main__":
    main()
