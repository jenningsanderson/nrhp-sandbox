#!/usr/bin/env python3
"""Hall, Col. David, House (107 King's Hwy., Lewes).
Evidence: NPS Text Section 7 + Photos pp.1-8 viewed (exterior p.1, interiors pp.3,5). Built last quarter 18th c., lower 2.5-story wing added early 19th c.; three-bay 2.5-story house, hewn white oak framing, original cypress shingles, wing cedar shakes over vertical beaded sheathing, front entrance with fine pediment, crossetted window architraves on facade. Photo: shingle siding, dark shutters, steep gable, end chimney, lower wing to one side set back.
MATCH: Chosen top candidate 83a403ee score 37.1 dist 2.9m area 205.9m2. Identity provisional: footprint is a merged/stepped polygon spanning ~17x20m, too big for main+wing alone (rear additions/neighbour merged); model main block on NE portion + lower wing on SW portion inside footprint, rear strip not modelled as house volume. Rejected d849398f 193.3m2 14.7m S as neighbouring house. Frame u=50deg NE along facade, v=140deg NW front. No Mapillary pano coverage (250m, 0 returned).
Frame u at 50 deg from east, v 90 deg CCW; anchor = footprint ring
vertex-mean, never the NRHP point. No procedural generator; explicit
dimensions from evidence above."""
import math, sys
from pathlib import Path
REF="76000585"; NAME="Hall, Col. David, House"; GERS="83a403ee-e3fe-4b93-bde8-2a844a5b2442"
ANG=50; EAVE=6.2; TOTAL=8.6
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.32, 0.29, 0.27, 1]; ACCENT=[0.13, 0.13, 0.14, 1]; TEXTURE="shingle-wall"
ANCHOR=(-75.1385587, 38.77382327)
FOOTPRINTS=[
 {'gersId': '83a403ee-e3fe-4b93-bde8-2a844a5b2442', 'version': 4, 'outline': [[-75.1384786, 38.7738859], [-75.1385649, 38.7739413], [-75.1386287, 38.773881], [-75.1385671, 38.7738414], [-75.1386171, 38.7737941], [-75.1385867, 38.7737746], [-75.1386183, 38.7737447], [-75.1385601, 38.7737073], [-75.1384508, 38.7738107], [-75.1385147, 38.7738517], [-75.1384786, 38.7738859]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b000000898c58d5dcc852c0f3aa73b10e634340e877503fdec852c009432e82106343405e32e94adfc852c076ff58880e6343404db38a48dec852c03ba5283c0d634340a6ca411adfc852c03cab60af0b634340470ac09adec852c0ddbccc0b0b63434023484a1fdfc852c007fafa100a634340f4812e2bdec852c096163fd708634340b986be60dcc852c0bee5a03a0c634340faa0c26cddc852c01dba8f920d634340898c58d5dcc852c0f3aa73b10e634340",-75.1385587,38.77382327)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)

    # Stage 5: main depth slimmed 9.7->7.0 m (rear v=1.8 aligns with the
    # footprint step and wing front; the v<1.8 strip is the merged rear
    # addition, not house volume). Wing refit inside the footprint polygon
    # (u-5.5..1.0, v-4.9..1.7) instead of protruding past its NW notch;
    # its ~7 m setback is footprint-encoded, verified against the step.
    s.box(0.9,9.9,1.6,9.0,0,0.4,mat='trim'); s.box(-5.7,1.2,-5.1,1.9,0,0.4,mat='trim')
    s.walls(1.2,9.7,1.8,8.8,0.4,6.2)
    s.roof_gable(1.2,9.7,1.8,8.8,6.2,8.6,axis='u',over=0.35)
    s.walls(-5.5,1.0,-4.9,1.7,0.4,5.4)
    s.roof_gable(-5.5,1.0,-4.9,1.7,5.4,7.4,axis='u',over=0.3)

    F=((1.2,8.8),(9.7,8.8)); Bk=((9.7,1.8),(1.2,1.8))
    W(F,[0.5],1.2,0.4,2.85,'door'); W(F,[0.18,0.82],0.95,1.05,2.75); W(F,[0.18,0.5,0.82],0.95,3.85,5.55)
    W(Bk,[0.25,0.75],0.9,1.05,2.75); W(Bk,[0.25,0.5,0.75],0.9,3.85,5.55)
    WF=((-5.5,1.7),(1.0,1.7)); WB=((1.0,-4.9),(-5.5,-4.9))
    W(WF,[0.45,0.78],0.9,1.0,2.6); W(WF,[0.18,0.45,0.78],0.85,3.6,5.0); W(WF,[0.18],1.0,0.4,2.6,'door')
    W(WB,[0.3,0.7],0.85,1.0,2.6); W(WB,[0.3,0.7],0.85,3.6,5.0)
    W(((-5.5,-4.9),(-5.5,1.7)),[0.5],0.85,1.0,2.6); W(((-5.5,-4.9),(-5.5,1.7)),[0.5],0.85,3.6,5.0)

    s.band(1.2,9.7,1.8,8.8,5.95,6.2,mat='trim',off=0.09)
    s.band(-5.5,1.0,-4.9,1.7,5.18,5.4,mat='trim',off=0.08)
    s.chimney(9.2,5.3,7.2,9.35,w=0.95,mat='accent')  # brick, not shingle-textured wall
    s.chimney(-5.0,-1.6,6.2,8.1,w=0.85,mat='accent')
    # Fine pediment entrance: shallow pediment + pilasters on the facade,
    # replacing the protruding porch box (Photo p.1 / Section 7).
    s.box(4.62,6.28,8.8,9.12,2.88,3.04,mat='trim')
    s.roof_gable(4.62,6.28,8.8,9.12,3.04,3.52,axis='v',over=0.08)
    for u in (4.72,6.18): s.box(u-0.09,u+0.09,8.8,8.94,0.4,2.88,mat='trim')
    # Crossetted architraves: stepped trim ears at facade window heads.
    for u in (2.73,5.45,8.17):
        for h in (2.75,5.55):
            s.box(u-0.62,u+0.62,8.82,8.92,h,h+0.16,mat='trim')
            s.box(u-0.62,u-0.46,8.82,8.92,h-0.28,h,mat='trim')
            s.box(u+0.46,u+0.62,8.82,8.92,h-0.28,h,mat='trim')
    for u in (2.73,8.17):
        for du in (-0.72,0.72):
            s.box(u+du-0.24,u+du+0.24,8.83,8.91,1.0,2.8,mat='accent')
            s.box(u+du-0.24,u+du+0.24,8.83,8.91,3.8,5.6,mat='accent')
    for du in (-0.72,0.72):  # centre-bay upper shutters (Photo p.1)
        s.box(5.45+du-0.24,5.45+du+0.24,8.83,8.91,3.8,5.6,mat='accent')
    for u in (-2.58,-0.43):  # wing facade shutters
        for du in (-0.68,0.68):
            s.box(u+du-0.22,u+du+0.22,1.73,1.81,0.95,2.65,mat='accent')
    s.steps(((4.7,9.12),(6.2,9.12)),0.5,w=1.5,top=0.4,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2/ridge 8.6 m from 2.5-story main block in Photo p.1; Overture height 5.34 m below eave, not used as total. Wing eave 5.4/ridge 7.4 m.",photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
