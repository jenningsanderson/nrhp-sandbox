#!/usr/bin/env python3
"""Chee Kung Tong Society Building (82000171). Evidence read/seen: nomination Section 7 + Photos p.1.
Two-story wood clubhouse c.1900s, approx 55x34 ft, trapezoid cinderblock addition east approx 19x32x14 ft; covered verandahs both floors, shingled intersecting gable roofs, fish-scale shingle gable ends in coloured stripes, scalloped architrave, chamfered posts, wheel/quatrefoil brackets, entrance gable carved bargeboard curved ends, diamond balustrade first floor, concrete entrance gate with Chinese-character lintel (gate not in footprint). Photo 1 front+side from NE: tall posts, two verandah levels, cross gable. Match: nearest 5133b5bc 8.9m, rectangle 24.1x11.1m = main+addition+verandah envelope; accepted. u NW along length, verandah SW long side, addition u+ end.
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "82000171"; NAME = "Chee Kung Tong Society Building"
GERS = "5133b5bc-1425-4bac-9150-a9505a6acf06"
FOOTPRINTS = [{'gersId': '5133b5bc-1425-4bac-9150-a9505a6acf06', 'version': 4, 'outline': [[-156.505206, 20.890145], [-156.5053, 20.890098], [-156.505191, 20.889907], [-156.505097, 20.889953], [-156.505206, 20.890145]]}]
ANG = 118.1; EAVE = 6.6; TOTAL = 8.6
WALL = [0.72, 0.66, 0.55, 1]; ROOF = [0.46, 0.43, 0.39, 1]  # weathered shingle
ACCENT = [0.55, 0.18, 0.14, 1]; TEXTURE = "clapboard"
ANCHOR = (-156.5051985, 20.89002575)
WKB = "01030000000100000005000000c6f7c5a52a9063c0abb2ef8ae0e3344067d5e76a2b9063c0293c6876dde3344079e750862a9063c0427bf5f1d0e33440d9092fc1299063c022fab5f5d3e33440c6f7c5a52a9063c0abb2ef8ae0e33440"
FOOTPRINTS=[
 {'gersId': '5133b5bc-1425-4bac-9150-a9505a6acf06', 'version': 4, 'outline': [[-156.505206, 20.890145], [-156.5053, 20.890098], [-156.505191, 20.889907], [-156.505097, 20.889953], [-156.505206, 20.890145]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)

    # Massing: 55x34ft two-story main block + verandah envelope + east cinderblock addition
    s.walls(-11.0, 4.6, -2.0, 5.2, 0, EAVE, sides="NESW")
    s.box(-11.3, 4.9, -5.5, -2.0, 3.15, 3.35, "trim")     # upper verandah floor
    s.box(-11.3, 4.9, -5.5, -2.0, 0, 0.25, "trim")        # lower verandah deck
    s.prism([(5.2,-3.4),(11.6,-1.6),(11.6,4.6),(5.2,5.2)],0,3.3,mat="trim",cap="roof")  # trapezoid cinderblock addition, pale vs wood main
    s.roof_gable(-11.0, 4.6, -2.0, 5.2, EAVE, 8.55, axis="u", over=0.45, gable="wall")  # main gable over house only
    s.roof_shed_v(-11.0, 4.6, -5.5, -1.9, 6.1, 6.75, over=0.35)  # separate lower-pitched verandah roof
    s.roof_gable(-4.4, -1.4, -5.5, -1.5, 6.75, 7.9, axis="v", over=0.35, gable="wall")  # entrance cross gable over door
    # === stage 2: openings/features ===
    for u in (-11.0,-7.8,-4.6,-1.4,1.8,4.7):
        s.column(u,-5.25,0.25,3.15,0.13,"trim"); s.column(u,-5.25,3.35,EAVE,0.13,"trim")
    s.rail(((-11.0,-5.25),(4.7,-5.25)),3.35,4.3,n=18)
    s.rail(((-11.0,-5.25),(4.7,-5.25)),0.25,1.2,n=18)
    front=((-11.0,-2.0),(4.6,-2.0))
    for t in (0.12,0.32,0.52,0.72,0.90):
        s.win(front,t,1.15,0.5,2.85,mat="trim"); s.win(front,t,1.15,3.8,6.15,mat="trim")
    s.win(front,0.52,1.5,0.25,2.9,"door")
    back=((4.6,5.2),(-11.0,5.2))
    for t in (0.18,0.45,0.72):
        s.win(back,t,1.1,0.9,2.8,mat="trim"); s.win(back,t,1.1,4.1,6.1,mat="trim")
    end=((-11.0,5.2),(-11.0,-2.0))
    for t in (0.3,0.7):
        s.win(end,t,1.1,0.9,2.8,mat="trim"); s.win(end,t,1.1,4.1,6.1,mat="trim")
    # === stage 3: materials/refinement ===
    s.band(-11.0,4.6,-5.5,5.2,6.25,6.55,mat="trim",off=0.07)   # scalloped architrave hint
    s.band(-11.0,4.6,-2.0,5.2,3.0,3.3,mat="trim",off=0.06)      # ornamental lintel/dentil band
    for u in (-11.08,4.68):                                     # fish-scale gable ends: thin coloured stripes only
        for hw,h in ((2.6,7.0),(1.9,7.5),(1.2,8.0)):
            s.box(u-0.07,u+0.07,1.6-hw,1.6+hw,h,h+0.18,"accent")
    for hw,h in ((1.05,7.15),(0.65,7.6)):                       # entrance-gable fish-scale stripes
        s.box(-2.9-hw,-2.9+hw,-5.62,-5.48,h,h+0.16,"accent")
    s.win(((5.2,-3.4),(11.6,-1.6)),0.5,1.0,1.0,2.6,mat="wall")  # addition opening
    for u in (-9.4,-6.2,-3.0,0.2,3.4):                          # brackets
        s.box(u-0.3,u+0.3,-5.45,-5.05,2.75,3.15,"trim")
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 6.6 m / total 8.6 m from nomination dimensions + Photo p.1 proportion.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate",
                      extras={"held": True, "heldReason": 'footprint length includes addition+verandahs; gate/trees not modelled; deteriorated condition in nomination'}))
