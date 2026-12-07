# Best AI Video Formula for Animation — make.fun entry

[![make.fun bounty](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![make.fun rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/fanka5540/ai-video-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![make.fun reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/fanka5540/ai-video-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

**THE THREE-PASS FORMULA. TEMPLATE: '[BLOCK pasted verbatim] + [action] + [place] + [light change] + Pixar-style 3D, soft warm light, 9:16'. BLOCK: 'MILO: small orange tabby, big green eyes, blue knitted scarf'. PASS 1 SHEET: train a FLUX.1 LoRA on a six-view Milo sheet; use it for every still. PASS 2 SEED-FRAME: one FLUX.1 Pro still per scene, seed 2027 locked; Kling 2.1 image-to-video, 5 s, creativity 0.35, camera locked or one slow push-in. PASS 3 STITCH: each clip's last frame opens the next clip; one DaVinci Resolve grade; export 1080x1920, 24 fps. SOUND LOCK: one Cartesia voice ID for every Milo meow; one rain loop and one Suno piano track under all scenes, piano at -16 dB. SCENE 1: block + 'walks in gentle rain, lantern unlit, wet street'. SCENE 2: block + 'lantern glows warm gold, rain turns to sparkles'. SCENE 3: block + 'shares the light with friends under one umbrella'. CARRY-OVER: LoRA, block, seed, scarf, rain loop and piano never change; only action and light lines move.**

Running `python3 main.py` writes the entry into `/output/entry.txt`; `generate.py` is identical; Python 3 standard library only.

Entry version: v2 (upgrade, 2026-12-07) — a new structure and tool chain replace v1's LOCK-IT-FIRST formula: three passes (sheet, seed-frame, stitch), a FLUX.1 LoRA character lock, Kling 2.1 animation, last-frame chaining between scenes, and the formula applied to all three scenes of the bounty's Milo story.
