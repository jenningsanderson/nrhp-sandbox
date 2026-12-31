#!/usr/bin/env python3
"""Cabot, T.H., Cottage (83004016), Snow Hill Rd., Dublin.
Evidence read/viewed: NPS nomination Text (Section 7 inventory form) + Photos PDF, cache-cheshire-4. 1899-1900 Georgian Revival 2-story frame house, long rectangular plan, hipped roof with pronounced overhanging eaves, 3-columned pergola across front sheltering main doorway, 6/6 windows in double/triple groups against wide clapboard, shutters, small central chimney. Photo viewed: triple-window end wall, long front with pergola columns right.
MATCH: assumptive identity_held: nearest 8.0m, score 32.0, long ML outline (25.1m axis at 60deg) converges with long rectangular plan; second candidate 27m/370m2 rejected as neighbouring Pumpelly-complex building, farther from point. GERS d4c8ce97-d59d-425a-88b8-8547585015ce v4, score 32.0, dist 8.0m, area 314.9m2, Overture 2026-12-16.0. Anchor = footprint ring vertex-mean, never NRHP point.
Frame: u at 60deg from east. No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="83004016"; NAME="Cabot, T.H., Cottage"; GERS="d4c8ce97-d59d-425a-88b8-8547585015ce"
ANG=60; EAVE=6.2; TOTAL=9.2
WALL=[0.93, 0.92, 0.89, 1]; ROOF=[0.28, 0.27, 0.26, 1]; ACCENT=[0.3, 0.36, 0.3, 1]; TEXTURE="clapboard"
ANCHOR=(-72.06783616666667, 42.898086166666666)
FOOTPRINTS=[
 {'gersId': 'd4c8ce97-d59d-425a-88b8-8547585015ce', 'version': 4, 'outline': [[-72.067773, 42.898022], [-72.067843, 42.898051], [-72.067733, 42.898192], [-72.06785, 42.898241], [-72.068002, 42.898044], [-72.067816, 42.897967], [-72.067773, 42.898022]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000051a39064560452c0548b8862f2724540cd902a8a570452c0ef91cd55f37245400af7cabc550452c0b1c398f4f772454027c286a7570452c09276a38ff972454002840f255a0452c03c2f151bf37245405089eb18570452c091f12895f072454051a39064560452c0548b8862f2724540",-72.06783616666667,42.898086166666666)
T,_th=uv_transform(ANG)

def build():
    s=UVSculptor(PTS,T,_th)
    # Stage 5: solid 20m pergola slab replaced by OPEN 3-column pergola only
    # at documented door bay (u~3.5); shutters added. 25.1m plan length kept
    # from footprint but flagged unverified in README.
    s.walls(-10.8,14.3,-1.5,9.5,0,6.2)
    s.roof_hip(-10.8,14.3,-1.5,9.5,6.2,9.2,5.5,over=0.7)
    F=((-10.8,-1.5),(14.3,-1.5)); B=((14.3,9.5),(-10.8,9.5)); W=((-10.8,9.5),(-10.8,-1.5)); E=((14.3,-1.5),(14.3,9.5))
    for t in (0.14,0.2,0.26,0.44,0.5,0.68,0.74,0.88):
        s.win(F,t,0.85,1.0,2.8); s.win(F,t,0.85,3.9,5.7)
        u=-10.8+t*25.1  # shutters flanking front 6/6 groups
        for du in (-0.62,0.62): s.box(u+du-0.15,u+du+0.15,-1.62,-1.5,1.0,2.8,mat='accent')
    s.win(F,0.57,1.1,0.15,2.8,'door')
    for t in (0.3,0.5,0.7): s.win(W,t,0.9,1.0,2.8); s.win(W,t,0.9,3.9,5.7)
    for t in (0.35,0.65): s.win(E,t,0.9,1.0,2.8); s.win(E,t,0.9,3.9,5.7)
    for t in (0.25,0.5,0.75): s.win(B,t,0.9,1.0,2.8); s.win(B,t,0.9,3.9,5.7)
    # open pergola at door bay: exactly 3 columns, front beam + spaced rafters
    for u in (1.1,3.5,5.9): s.column(u,-4.0,0,3.15,0.16)
    s.box(0.7,6.3,-4.22,-3.92,3.15,3.38,mat='trim')  # front beam
    s.box(0.7,6.3,-1.72,-1.5,3.15,3.38,mat='trim')   # wall plate
    for u in (0.9,1.9,2.9,3.9,4.9,5.9):
        s.box(u-0.09,u+0.09,-4.35,-1.4,3.38,3.55,mat='trim')  # open rafters
    s.box(0.7,6.3,-4.35,-1.4,0,0.22,mat='trim')  # pergola terrace/deck
    s.chimney(2.0,4.0,8.2,10.0,w=0.9,mat='roof')  # small central chimney
    s.band(-10.8,14.3,-1.5,9.5,0,0.5,mat='roof',off=0.05)
    s.steps(F,0.57,w=2.0,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.2m from 2-story form + photo hip proportion; no Overture height.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
