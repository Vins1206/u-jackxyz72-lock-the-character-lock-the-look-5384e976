# Lock the Character, Lock the Look

[![make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Vins1206/u-jackxyz72-lock-the-character-lock-the-look-5384e976/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/Vins1206/u-jackxyz72-lock-the-character-lock-the-look-5384e976/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

Bounty: https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976

`main.py` (pure Python stdlib) prints ONE reusable AI-video formula for
short animated stories, capped at 1,000 characters (asserted in code;
current output: 990 characters). It covers, in numbered steps with
concrete defaults:

1. Character reference sheet + identity anchors (face, hair, outfit,
   palette, proportions) for an original hero.
2. Shot-prompt template (character anchors, action, setting, camera,
   lighting, style, negative prompt).
3. Continuity rules (seed, reference image, LoRA/adapter, wardrobe /
   prop / background lock, multi-shot end-frame chaining).
4. Sound (locked voice profile, dialogue timing, lip-sync, ambience,
   music levels, SFX).
5. QC/export (upscale, frame interpolation, deflicker, artifact
   inpainting, export settings) plus a troubleshooting FIX line.

Run: `python3 main.py`
