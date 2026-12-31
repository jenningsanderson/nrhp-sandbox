#!/usr/bin/env python3
"""Ket Hing Society Building (82000172). Evidence read/seen: nomination Section 7 + Photos p.1.
Main two-story clubhouse c.1907, single-wall, verandahs across front both floors, low main gable corrugated iron, boxed cornices, sawn bargeboards, scalloped-shingle gable ends with arched louvered vents, double five-panel doors flanked by red/gold Chinese panels, one-story shed attached rear; complex also store/dwelling SW and kitchen NE (not modelled). Photo 1 front+side SW: dark walls, white posts/rails, plain side wall one upper window, front steps. Match: nearest f3cc24f6 17.5m rectangle 10.9x6.4m plausible clubhouse depth/front width; 1853e80f L-shape 36.9m likely another complex building, rejected for main. u along depth NNE, front u+ end.
Sculpt origin = footprint ring vertex-mean anchor. No arguments; writes
candidate.gltf beside itself. No generator, no photo textures."""
import math, sys
from pathlib import Path

REF = "82000172"; NAME = "Ket Hing Society Building"
GERS = "f3cc24f6-4c40-4d12-89d6-3a74306cd5da"
FOOTPRINTS = [{'gersId': 'f3cc24f6-4c40-4d12-89d6-3a74306cd5da', 'version': 4, 'outline': [[-156.350203, 20.706342], [-156.350144, 20.706325], [-156.350113, 20.706419], [-156.350172, 20.706436], [-156.350203, 20.706342]]}]
ANG = 72.7; EAVE = 6.4; TOTAL = 8.3
WALL = [0.49, 0.44, 0.37, 1]; ROOF = [0.55, 0.56, 0.55, 1]  # wall texture x factor below = dark walls [0.24,0.19,0.14] per Photo p.1
ACCENT = [0.62, 0.16, 0.12, 1]; TEXTURE = "clapboard"
ANCHOR = (-156.350158, 20.7063805)
WKB = "01030000000100000005000000c1feebdc348b63c08eca4dd4d2b43440809c3061348b63c0e25817b7d1b43440f19c2d20348b63c0e54526e0d7b4344032ffe89b348b63c091b75cfdd8b43440c1feebdc348b63c08eca4dd4d2b43440"
FOOTPRINTS=[
 {'gersId': 'f3cc24f6-4c40-4d12-89d6-3a74306cd5da', 'version': 4, 'outline': [[-156.350203, 20.706342], [-156.350144, 20.706325], [-156.350113, 20.706419], [-156.350172, 20.706436], [-156.350203, 20.706342]]},
]
HERE = Path(__file__).resolve().parent
ROOT = next(q for q in HERE.parents if (q / "pipeline/sculpt_lib.py").exists())
sys.path.insert(0, str(ROOT / "pipeline")); sys.path.insert(0, str(ROOT / "pipeline" / "manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model

PTS = footprint_from_wkb(WKB, *ANCHOR)
T, _th = uv_transform(ANG)


def build():
    s = UVSculptor(PTS, T, _th)

    # Massing: narrow two-story clubhouse, front verandah bay, rear shed
    s.walls(-4.2, 3.2, -3.1, 3.1, 0.45, EAVE, sides="NESW")
    s.box(-5.45,-4.2,-2.8,2.8,0.45,2.9,"wall")            # rear one-story shed
    s.box(-5.55,-4.1,-2.9,2.9,2.9,3.08,"roof")            # shed roof: simple low slab, no broken planes
    s.box(3.2,5.45,-3.2,3.2,0.35,0.55,"trim")             # verandah deck
    s.box(3.2,5.45,-3.2,3.2,3.3,3.5,"trim")               # upper verandah floor
    s.roof_gable(-4.4,3.2,-3.2,3.2,EAVE,TOTAL,axis="u",over=0.45,gable="wall")  # low main gable over house only
    s.roof_shed_u(3.1,5.65,-3.2,3.2,6.55,6.0,over=0.3)    # separate lower-pitched verandah roof
    # === stage 2: openings/features ===
    for v in (-3.0,-1.0,1.0,3.0):
        s.column(5.25,v,0.55,3.3,0.11,"trim"); s.column(5.25,v,3.5,EAVE,0.11,"trim")
    s.rail(((5.25,-3.0),(5.25,3.0)),3.5,4.45,n=8)
    s.rail(((5.25,-3.0),(5.25,3.0)),0.55,1.5,n=8)
    front=((3.2,-3.1),(3.2,3.1))
    s.win(front,0.5,1.5,0.55,2.95,"door")                 # double doors
    for t in (0.16,0.84):
        s.win(front,t,1.05,0.9,2.9,mat="trim"); s.win(front,t,1.05,3.9,6.05,mat="trim")
    s.win(front,0.5,1.2,3.9,6.05,"door")
    for seg in (((-4.2,-3.1),(3.2,-3.1)),((3.2,3.1),(-4.2,3.1))):
        s.win(seg,0.35,1.0,4.1,5.9,mat="trim")  # plain side walls, one upper window (Photo p.1)
    s.steps(((5.45,-1.2),(5.45,1.2)),0.5,w=2.2,top=0.55,n=3)
    # === stage 3: materials/refinement ===
    for t in (0.34,0.66):                                 # red/gold panels flanking doors (only red)
        s.box(3.28,3.42,-3.1+6.2*t-0.25,-3.1+6.2*t+0.25,0.7,2.9,"accent")
    s.win(((3.28,-1.2),(3.28,1.2)),0.5,0.7,EAVE+0.35,TOTAL-0.45,"arch",mat="trim")  # arched louvered vent in main gable end
    for hw,h in ((2.4,EAVE+0.12),(1.7,EAVE+0.55)):        # scalloped-shingle gable stripes, pale
        s.box(3.2,3.3,-hw,hw,h,h+0.15,"trim")
    s.band(-4.2,3.2,-3.1,3.1,6.05,6.35,mat="trim",off=0.06)  # boxed cornice
    s.box(5.5,5.68,-3.3,3.3,5.78,6.02,"trim")             # verandah-roof bargeboard hint
    return s


SPEC = ModelSpec(REF, NAME, GERS, WALL, ROOF, ACCENT, TEXTURE, EAVE, TOTAL,
                 "Eave 6.4 m / total 8.3 m from nomination dimensions + Photo p.1 proportion.")

if __name__ == "__main__":
    print(write_model(SPEC, build().B.g, HERE, "candidate", stage=5, wall_color_from_stage=5,
                      extras={"held": True, "heldReason": 'complex of three structures; main clubhouse only; match assumptive nearest plausible rectangle'}))
