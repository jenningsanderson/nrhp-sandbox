#!/usr/bin/env python3
"""Civilian Conservation Corps Camp in Kok'e State Park, HI 550 (built 1935).
Nomination Section 7: complex of eleven surviving wood-frame buildings
around a 126x114 ft grassed quadrangle; single-story, elevated, mostly
board-and-batten, corrugated-metal gable roofs, single-wall construction
with interior girts; paint scheme Park Green walls, Spanish White trim, red
roof. Building #2 (Camp Administration, museum offices): long narrow
four-rooms-in-a-row, 812 sq ft, long porch facing the courtyard, evenly
spaced six-over-six double-hung windows, original paneled doors, south side
taller with more stairs. Site plan (Text PDF p.18) and photos (7: Cooler,
Mess Hall/Supply, courtyard, Executive, gas house, generator, Ranger's
Cabin) viewed. Footprint: Overture GERS b525cb86 point-in + polygon-overlap,
88.8 m2 (956 sq ft incl. porch) 10.8x8.2 m ML rectangle - area converges
with Building #2 plus its porch and the NRHP point falls in it, so it is
modelled as Building #2, but the near-square ML shape does not by itself
confirm the identification; flagged provisional. Rest of camp unmodelled.
Sculpt origin = footprint ring vertex-mean anchor, never the NRHP point."""
import math, sys
from pathlib import Path
REF="96001504"; NAME="Civilian Conservation Corps Camp in Kok'e State Park"; GERS="b525cb86-14b0-4b2c-bc6a-6d5cab40b9ab"
EAVE=3.4; TOTAL=5.0
WALL=[0.16,0.28,0.20,1]; ROOF=[0.55,0.22,0.16,1]; ACCENT=[0.85,0.83,0.76,1]; TEXTURE="clapboard"
ANCHOR=(-159.6593795,22.129855)
FOOTPRINTS=[
 {'gersId': 'b525cb86-14b0-4b2c-bc6a-6d5cab40b9ab', 'version': 4, 'outline': [[-159.659345, 22.129907], [-159.659443, 22.129872], [-159.659414, 22.129803], [-159.659316, 22.129838], [-159.659345, 22.129907]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import Frame, footprint_from_wkb, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ff78af5a19f563c07f85cc954121364070d234281af563c086aa984a3f213640c99063eb19f563c035ecf7c43a2136405837de1d19f563c02ec72b103d213640ff78af5a19f563c07f85cc9541213640",ANCHOR[0],ANCHOR[1])
from manual_lib import Builder

def build():
    B = Builder(PTS)
    # Frame u along the 10.8 m footprint axis (21 deg), v across 8.2 m.
    # Porch on the +v (courtyard) long side; building elevated on piers.
    F = Frame(0, 0, 21)
    # --- massing:: elevated block + corrugated gable roof + porch mass ---
    F.walls(B, -5.4, 5.4, -4.1, 2.3, EAVE, mat="wall", h0=0.55)   # main block
    F.gable(B, -5.4, 5.4, -4.1, 2.3, EAVE, TOTAL, axis="u", over=0.55)
    F.slab(B, -5.4, 5.4, 2.3, 4.1, 0.45, 0.62, mat="trim")        # porch deck
    F.quad3(B, [(-5.7, 4.45, 2.95), (5.7, 4.45, 2.95),
                (5.7, 2.25, 3.55), (-5.7, 2.25, 3.55)], "roof")   # porch shed roof
    for u in (-4.9, -2.45, 0, 2.45, 4.9):
        for v in (-3.8, 2.0):
            F.box_at(B, u, v, 0.32, 0.32, 0, 0.55, mat="trim")    # piers
    # porch posts + cross-braced railing (camp vernacular)
    for u in (-5.15, -2.6, 0, 2.6, 5.15):
        F.col(B, u, 3.95, 0.62, 2.95, r=0.075, mat="trim", square=True)
    a, b = F.seg(-5.3, 4.02, 5.3, 4.02)
    B.strip(a, b, 1.42, 1.56, "trim", 0.04)
    for t in (0.1, 0.3, 0.5, 0.7, 0.9):
        B.rect(a, b, t, 0.09, 0.62, 1.5, mat="trim")
    # evenly spaced 6/6 windows + paneled doors on porch wall
    a, b = F.seg(-5.4, 2.36, 5.4, 2.36)
    for t in (0.13, 0.38, 0.63, 0.88):
        B.rect(a, b, t, 1.05, 1.35, 2.85)
    for t in (0.255, 0.755):
        B.door(a, b, t, 1.0, 0.62, 2.75)
    # rear (south, taller) face: 6/6 windows, door + concrete stairs
    a, b = F.seg(5.4, -4.16, -5.4, -4.16)
    for t in (0.16, 0.42, 0.68, 0.9):
        B.rect(a, b, t, 1.05, 1.35, 2.85)
    B.door(a, b, 0.55, 1.0, 0.62, 2.75)
    B.steps(F.T(-0.55, -4.16), F.T(0.55, -4.16), 0.5, w=1.6, top=0.62, n=3)
    # gable-end windows
    for u in (5.46, -5.46):
        a, b = F.seg(u, -3.2, u, 1.4)
        B.rect(a, b, 0.5, 1.0, 1.4, 2.8)
    # board-and-batten rhythm: thin battens on long walls, white corner
    # boards + eave trim, gable vents
    for v in (2.36, -4.16):
        for i in range(19):
            F.box_at(B, -5.4 + 10.8 * (i + 0.5) / 19, v, 0.08, 0.06, 0.55, EAVE, mat="trim")
    F.band(B, -5.4, 5.4, -4.1, 2.3, EAVE - 0.18, EAVE, mat="trim", off=0.06)
    for u in (5.48, -5.48):
        a, b = F.seg(u, -1.45, u, -0.35)
        B.rect(a, b, 0.5, 0.55, 3.85, 4.45, mat="accent")
    return B

SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Single-story elevated board-and-batten camp building; Park Green walls, Spanish White trim, red corrugated roof per nomination.")
def main():
    B=build()
    print(REF,write_model(SPEC,B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
