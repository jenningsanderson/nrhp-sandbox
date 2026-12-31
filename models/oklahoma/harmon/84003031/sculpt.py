#!/usr/bin/env python3
"""Harmon County Courthouse (84003031), W. Hollis St., Hollis.
Evidence: 1926 four-story polychrome brick Plains Commercial courthouse, limestone accents, stone cornice with low brick parapet, four brick pilasters separating tripartite window groupings, decorative stone insets/parquet brickwork between 2nd-3rd floors, cut-stone doorways with bracketed pediments, recessed double doors. Photo viewed: south front facing north, five-bay rhythm with tripartite center groups.
MATCH: Chosen candidate 0 score 90 point-in-footprint area 579.4m2 28x21m, width fits photo facade proportion; flagged: candidate 1 south is OSM-named Harmon County Courthouse (474m2) - possible annex/duplicate, identity_held for judge/coordinator check. Anchor = footprint ring vertex-mean, never NRHP point.
Frame angle 0 deg; explicit dimensions/features from evidence; no procedural generator."""
import math, sys
from pathlib import Path
REF="84003031"; NAME='Harmon County Courthouse'; GERS="6afdcdd7-2f43-443c-a185-09fa52d1d450"
ANG=0; EAVE=15.0; TOTAL=16.2
WALL=[0.48, 0.3, 0.26, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.78, 0.72, 0.62, 1]; TEXTURE="brick"
ANCHOR=(-99.91885122,34.68462695)
FOOTPRINTS=[{'gersId': '6afdcdd7-2f43-443c-a185-09fa52d1d450', 'version': 4, 'outline': [[-99.9190028, 34.6847211], [-99.9190015, 34.6845314], [-99.9186996, 34.6845328], [-99.918701, 34.6847225], [-99.9190028, 34.6847211]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000adbb1ef1d0fa58c0c9b0e5f0a457414065deaaebd0fa58c0e40a94b99e5741404a3668f9cbfa58c0088552c59e5741405c7347ffcbfa58c0ed2aa4fca4574140adbb1ef1d0fa58c0c9b0e5f0a4574140",-99.91885122,34.68462695)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-14,14,-10.5,10.5,0,EAVE)
    s.box(-14.2,14.2,-10.7,10.7,EAVE,15.5,mat='trim'); s.box(-13.8,13.8,-10.3,10.3,15.5,TOTAL,mat='wall')
#STAGE2
    Sf=((14,-10.5),(-14,-10.5)); Nf=((-14,10.5),(14,10.5)); Ef=((14,-10.5),(14,10.5)); Wf=((-14,10.5),(-14,-10.5))
    for fl,(h0,h1) in enumerate([(1.4,3.4),(5.0,7.2),(8.6,10.8),(12.0,14.0)]):
        for t in (0.08,0.92): s.win(Sf,t,1.1,h0,h1); s.win(Nf,t,1.1,h0,h1)
        for c in (0.3,0.5,0.7):
            for dt in (-0.045,0,0.045): s.win(Sf,c+dt,0.95,h0,h1); s.win(Nf,c+dt,0.95,h0,h1)
        for t in (0.2,0.4,0.6,0.8): s.win(Ef,t,1.1,h0,h1); s.win(Wf,t,1.1,h0,h1)
    s.win(Sf,0.5,2.2,0.2,3.4,'door'); s.win(Nf,0.5,2.2,0.2,3.4,'door')
#STAGE3
    for u in (-8.4,-2.8,2.8,8.4):
        s.box(u-0.45,u+0.45,-10.75,-10.45,0,15.0,mat='wall')  # south pilasters
        s.box(u-0.45,u+0.45,10.45,10.75,0,15.0,mat='wall')  # north pilasters (stage-5)
    for u in (-5.6,0,5.6):  # decorative stone insets / parquet brickwork between 2nd-3rd floors
        s.box(u-1.1,u+1.1,-10.72,-10.5,7.45,8.35,mat='trim'); s.box(u-1.1,u+1.1,10.5,10.72,7.45,8.35,mat='trim')
        s.box(u-0.7,u+0.7,-10.78,-10.55,7.65,8.15,mat='accent'); s.box(u-0.7,u+0.7,10.55,10.78,7.65,8.15,mat='accent')
    s.band(-14,14,-10.5,10.5,14.45,15.0,mat='trim',off=0.12)
    s.band(-14,14,-10.5,10.5,3.9,4.25,mat='trim',off=0.08)
    s.box(-1.8,1.8,-11.1,-10.4,3.5,4.0,mat='trim')  # pedimented entry surround
    s.steps(Sf,0.5,w=3.2,top=0.5,n=3)

    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 15.0m/total 16.2m from stories in nomination + photo proportion; Overture height not used as total.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
