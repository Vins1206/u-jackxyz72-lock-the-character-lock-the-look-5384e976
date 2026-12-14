#!/usr/bin/env python3
"""Lock the Character, Lock the Look.

Prints ONE reusable AI-video formula for short animated stories.
Pure stdlib. Output is capped at 1,000 characters (asserted below).
Original character; no copyrighted designs.
"""

FORMULA = """LOCK THE LOOK: reusable AI-video formula
1 SHEET: Hero(orig) 'Mio,9,round face,amber eyes,black bob+red clip,teal hoodie,mustard shorts,4-head proportions;palette teal/mustard/red'. Ref sheet:front/side/back/expressions; paste identity anchors verbatim every prompt;never redesign.
2 SHOT: '[anchors]+[action]+[setting]+[camera:35mm med,push-in]+[lighting:soft window]+[style:flat 2D] --neg morphing face,extra fingers,outfit change'; 3-5s/shot.
3 CONTINUITY: Lock seed+ref image(denoise .35-.5),or LoRA/adapter if any; lock wardrobe/props/background; N end-frame=N+1 start; match direction/eyeline.
4 SOUND: Voice profile locked(age/pitch/accent+sample); dialogue <=12 chars/s,record first,lip-sync visemes; ambience -24dB,music -18dB under voice,SFX on beats.
5 QC: Edit>upscale 2x>interpolate 24fps; deflicker; inpaint artifacts; check anchors; export H.264 1080x1920/1920x1080,-14LUFS.
FIX drift:raise ref/lower denoise;outfit:repeat anchors+neg;lip:re-time;flicker:lock seed+deflicker."""


def main() -> None:
    assert len(FORMULA) <= 1000, f"formula too long: {len(FORMULA)} chars"
    print(FORMULA)


if __name__ == "__main__":
    main()
