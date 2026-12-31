#!/usr/bin/env python3
"""83001395 Green Mansion (94-96 E. Main St., Newark).
Evidence: Text D: 'oblong, three-story, brick building with a flat roofline'; 'green serpentine facade'; 'two-story bay window at each end, joined in the center by an ornate two-tiered porch featuring paneled columns, jigsawn railing'; 'pair of doors with round-arched molded panels'; windows 1/1, floor-to-ceiling first floor, progressively shorter above; 'molded box cornice with scroll brackets outlines the roofline of the facade only'; side elevations 7-course common bond with 2-story rear bay; 'three-story brick addition obscures the rear'. Photo SW elevation confirms. Later history (web): rear demolished 2019-22, front ~34 ft retained and incorporated into Hyatt Place hotel behind — footprint is that retained front; hotel not modelled.
MATCH: REASSIGNED: top candidates (unnamed, score 38.1/37.0, dist 1.9/3.0 m from NRHP point) rejected — NRHP point is ~71 m west of the building. Chosen 5th candidate exact name 'Green Mansion' gers ddca5fa7, score 25.0, dist 70.7 m from (wrong) NRHP point, area 135.1 m2, at 94-96 E. Main St (coords 39.68361,-75.74944 corroborate). Footprint ANG-9 u-7.6..7.4 v-4.2..8.9 = retained front portion only; depth truncated by hotel incorporation.
Frame u at -9 deg from east, v 90 deg CCW; anchor = footprint ring vertex-mean, never the NRHP point. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83001395"; NAME="Green Mansion"; GERS="ddca5fa7-cea6-4d8d-a0cc-1df641bc42c6"
ANG=-9; EAVE=10.8; TOTAL=11.4
WALL=[0.42, 0.52, 0.38, 1]; ROOF=[0.28, 0.28, 0.3, 1]; ACCENT=[0.15, 0.18, 0.2, 1]; TEXTURE="ashlar"
ANCHOR=(-75.74950164285714, 39.68346399285714)
FOOTPRINTS=[
 {'gersId': 'ddca5fa7-cea6-4d8d-a0cc-1df641bc42c6', 'version': 2, 'outline': [[-75.7494142, 39.6834612], [-75.7494294, 39.6835359], [-75.7495051, 39.6835267], [-75.7495809, 39.6835176], [-75.7495703, 39.6834655], [-75.7495821, 39.6834641], [-75.7495776, 39.6834419], [-75.7495562, 39.6834326], [-75.7495374, 39.6834357], [-75.749524, 39.6834305], [-75.7494542, 39.6834378], [-75.7494435, 39.683444], [-75.7494274, 39.683444], [-75.7494207, 39.6834584], [-75.7494142, 39.6834612]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model, P
PTS=footprint_from_wkb("0103000000010000000f0000001d0afa66f6ef52c0df0a17a87bd743404ceabaa6f6ef52c02b12b81a7ed74340da2b3de4f7ef52c0ae388bcd7dd7434033cd2a22f9ef52c0c61e35817dd743406323b5f5f8ef52c0de3829cc7bd74340b04a3327f9ef52c0bbbe6ac07bd743401b745314f9ef52c0a99b30067bd74340e66091baf8ef52c098022db87ad743403f08b76bf8ef52c09d352ed27ad743404be48233f8ef52c0624b8fa67ad7434064b6bf0ef7ef52c0d3eccbe37ad74340c9acdee1f6ef52c0df52ce177bd743407c6e579ef6ef52c0df52ce177bd74340825c3d82f6ef52c097169a907bd743401d0afa66f6ef52c0df0a17a87bd74340",-75.74950164285714,39.68346399285714)
T,_th=uv_transform(ANG)

def massing(s):
    # Stage 5: retained-front footprint (to v6.6) is NOT the whole building.
    # Model documented full oblong depth beyond it, anchored on the same
    # footprint origin and flagged inferred: main block extended to v12.8
    # (15.1 m deep vs 13.7 m facade width), two-story side bays toward the
    # rear, and a three-story brick rear addition v12.8..17.6 obscuring the
    # rear elevation. No numeric depth is documented; extension is inferred
    # from 'oblong' + side/rear-bay text and the SW photo, not surveyed.
    s.box(-7.0,7.1,-4.4,12.9,0,0.35,mat='trim'); s.box(-5.4,5.6,12.7,17.8,0,0.35,mat='trim')
    s.walls(-6.8,6.9,-2.3,12.8,0,10.8); s.box(-6.9,7.0,-2.4,12.9,10.8,11.05,mat='roof')
    for u0,u1 in ((-7.7,-6.8),(6.9,7.8)):  # two-story side bays toward rear (west serpentine-faced per text)
        s.walls(u0,u1,8.6,11.4,0,7.6); s.box(u0-0.1,u1+0.1,8.5,11.5,7.6,7.9,mat='roof')
    s.walls(-5.2,5.4,12.8,17.6,0,9.9); s.box(-5.3,5.5,12.7,17.7,9.9,10.2,mat='roof')  # 3-story rear addition
    s.walls(6.9,9.6,-4.1,-1.0,0,3.4); s.box(6.8,9.7,-4.2,-0.9,3.4,3.65,mat='roof')  # documented 1-story east wing, serpentine facing
    for u0,u1 in ((-6.8,-4.6),(4.7,6.9)):  # two-story end bays
        s.walls(u0,u1,-4.1,-2.3,0,7.6); s.box(u0-0.1,u1+0.1,-4.2,-2.2,7.6,7.9,mat='roof')
    s.box(-3.6,3.6,-4.35,-2.25,3.55,3.85,mat='trim'); s.box(-3.6,3.6,-4.35,-2.25,7.3,7.65,mat='roof')  # two-tier porch decks
def openings(s):
    for uc in (-5.7,5.8):
        s.win(((uc-0.65,-4.1),(uc+0.65,-4.1)),0.5,1.15,0.5,3.4); s.win(((uc-0.65,-4.1),(uc+0.65,-4.1)),0.5,1.15,4.2,7.2)
        s.win(((uc-0.65,-2.3),(uc+0.65,-2.3)),0.5,1.15,8.2,10.3)
    for u in (-2.2,-0.75,0.75,2.2):
        s.win(((u-0.5,-2.3),(u+0.5,-2.3)),0.5,0.9,4.2,7.1); s.win(((u-0.5,-2.3),(u+0.5,-2.3)),0.5,0.9,8.2,10.3)
    s.win(((-1.5,-2.3),(0,-2.3)),0.5,1.2,0.15,3.2,"door"); s.win(((0,-2.3),(1.5,-2.3)),0.5,1.2,0.15,3.2,"door")
    for v in (-0.7,2.2,5.1,7.6):  # regular side bays along full oblong depth; door replaces ground bay at v2.2 (both sides entered per text)
        for x in (-6.8,6.9):
            if v==2.2: s.win(((x,v-0.55),(x,v+0.55)),0.5,1.0,0.15,3.1,"door")
            else: s.win(((x,v-0.5),(x,v+0.5)),0.5,0.9,0.6,3.4)
            s.win(((x,v-0.5),(x,v+0.5)),0.5,0.9,4.3,7.1); s.win(((x,v-0.5),(x,v+0.5)),0.5,0.9,8.3,10.3)
    for x in (-7.7,7.8):  # side-rear bay windows, two floors
        s.win(((x,9.5),(x,10.5)),0.5,0.9,0.6,3.4); s.win(((x,9.5),(x,10.5)),0.5,0.9,4.3,7.1)
    for u in (-3.4,0.1,3.6):  # rear addition: regular 3 bays, windows shorten upward
        s.win(((u-0.5,17.6),(u+0.5,17.6)),0.5,0.9,0.6,3.4); s.win(((u-0.5,17.6),(u+0.5,17.6)),0.5,0.9,4.3,7.0); s.win(((u-0.5,17.6),(u+0.5,17.6)),0.5,0.9,7.8,9.5)
    for x in (-5.2,5.4):
        s.win(((x,14.7),(x,15.7)),0.5,0.9,0.6,3.4); s.win(((x,14.7),(x,15.7)),0.5,0.9,4.3,7.0); s.win(((x,14.7),(x,15.7)),0.5,0.9,7.8,9.5)
    s.win(((7.7,-4.1),(8.8,-4.1)),0.5,1.0,0.7,2.9)  # east wing front window
def refine(s):
    for u in (-3.3,-1.1,1.1,3.3):
        s.column(u,-4.15,0.3,3.55,0.13); s.column(u,-4.15,3.85,7.3,0.13)
    s.rail(((-3.5,-4.2),(3.5,-4.2)),3.85,4.75,n=13)
    s.box(-6.95,7.05,-2.58,-2.22,10.35,10.85,mat='trim')  # molded box cornice on facade only (text), not wrapped
    s.brackets(((-6.6,-2.45),(6.7,-2.45)),10.35,n=16)
    s.band(-6.8,-4.6,-4.1,-2.3,7.35,7.65,mat='trim',off=0.1); s.band(4.7,6.9,-4.1,-2.3,7.35,7.65,mat='trim',off=0.1)
    s.steps(((-1.5,-4.35),(1.5,-4.35)),0.5,w=2.6,top=0.35,n=2)

def build():
    s=UVSculptor(PTS,T,_th); massing(s); openings(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 10.8/cornice 11.4 m (3-story, Photo p.1); flat roofline per text.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
