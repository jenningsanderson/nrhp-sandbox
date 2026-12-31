#!/usr/bin/env python3
"""Monkton Borough Baptist Church (88003121), Monkton, Addison County, VT.
Evidence: Monkton Borough Baptist Church 1811: large 2-story Federal wood frame, 5 bays wide/deep, projecting pediment on four monumental Doric columns, three round-arched doors (Sec.7 via survey).
Evidence: Triglyph entablature, 1854 one-tier belfry with spire, sheet-metal gable roof.
Match: reassigned: chosen f362528f 16x15.2m rectangle at address; top candidate merged complex. Chosen f362528f-7cf9-46f8-a195-ad8587d49a71 score 0.0 dist 107.1m.
Footprint problem: weak match reassessed
Anchor = footprint ring vertex-mean, never the NRHP point. Frame u at 66.7 deg.
No procedural generator; explicit dimensions from evidence above. Rounds: stage-1
massing, stage-2 identity/openings, stage-3 materials/refinement, stage-5 judge fix (candidate)."""
import sys
from pathlib import Path
REF="88003121"; NAME='Monkton Borough Baptist Church'; GERS="f362528f-7cf9-46f8-a195-ad8587d49a71"
ANG=66.7; EAVE=7.0; TOTAL=18.0
WALL=[0.92, 0.9, 0.85]; ROOF=[0.55, 0.57, 0.59]; ACCENT=[0.16, 0.2, 0.24]; TEXTURE="clapboard"
ANCHOR=(-73.13532735, 44.231493799999996)
FOOTPRINTS=[
 {'gersId': 'f362528f-7cf9-46f8-a195-ad8587d49a71', 'version': 1, 'outline': [[-73.1352261, 44.2315519], [-73.1353388, 44.2315864], [-73.1354286, 44.2314357], [-73.1353159, 44.2314012], [-73.1352261, 44.2315519]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000500000033445f8ba74852c0d0e91e7ea31d464050f81164a94852c06419879fa41d46405bfcb7dcaa4852c03d505daf9f1d46403e480504a94852c0a920f58d9e1d464033445f8ba74852c0d0e91e7ea31d4640",-73.13532735,44.231493799999996)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    def W(seg,ts,w,h0,h1,kind="rect"):
        for t in ts: s.win(seg,t,w,h0,h1,kind)
    # stage-1 massing/footprint lock
    s.walls(-7.0,7.0,-6.5,6.5,0,7.0)  # stage-5: walls pulled inside footprint
    s.roof_gable(-7.0,7.0,-6.5,6.5,7.0,10.4,axis='u')
    # stage-2 identity/openings
    W(((-7.0,-6.5),(7.0,-6.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.4,3.6,'rect')
    W(((7.0,6.5),(-7.0,6.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.4,3.6,'rect')
    W(((-7.0,6.5),(-7.0,-6.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.4,3.6,'rect')
    W(((7.0,-6.5),(7.0,6.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,1.4,3.6,'rect')
    W(((-7.0,-6.5),(7.0,-6.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.6,6.6,'rect')
    W(((7.0,6.5),(-7.0,6.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.6,6.6,'rect')
    W(((-7.0,6.5),(-7.0,-6.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.6,6.6,'rect')
    W(((7.0,-6.5),(7.0,6.5)),[0.1, 0.3, 0.5, 0.7, 0.9],1.05,4.6,6.6,'rect')
    s.win(((-7.0,6.5),(-7.0,-6.5)),0.5,1.35,0.2,2.9,'door')
    s.box(-9.2,-7.0,-6.5,6.5,0,0.7,mat='wall')
    for v in (-5.7,-1.9,1.9,5.7): s.column(-8.7,v,0.7,7.4,r=0.45)
    s.box(-9.3,-6.9,-6.8,6.8,7.4,8.3,mat='trim'); s.roof_gable(-9.3,-6.9,-6.8,6.8,8.3,10.9,axis='u',over=0.2)
    s.box(-2.0,2.0,-2.0,2.0,10.2,13.0,mat='trim'); s.box(-1.6,1.6,-1.6,1.6,13.0,15.8,mat='trim')
    s.win(((-1.6,1.6),(1.6,1.6)),0.5,1.8,13.4,15.3,'arch'); s.pyramid(0,0,1.85,1.85,15.8,18.0,mat='roof')
    # stage-3 materials/refinement
    s.band(-7.0,7.0,-6.5,6.5,6.55,7.0,mat='trim',off=0.13)
    def POLY(seg,t,w,pts,mat='accent'): s.B.poly(s.T(*seg[0]),s.T(*seg[1]),t,w,pts,mat,0.10)

    # stage-5 fix: triglyph entablature, three round-arched doors, belfry louvers
    for i in range(13):
        v=-6.0+i*1.0; s.box(-9.42,-9.28,v-0.22,v+0.22,7.5,8.2,mat='accent')
    seg=((-7.0,6.5),(-7.0,-6.5))
    for t in (0.25,0.5,0.75):
        POLY(seg,t,1.9,[(-.5,0.55),(.5,0.55),(.5,4.1),(-.5,4.1)],'trim')
        s.win(seg,t,1.45,0.7,3.95,'arch')
    for bseg in [((-1.6,1.6),(1.6,1.6)),((1.6,-1.6),(-1.6,-1.6)),
                 ((-1.6,-1.6),(-1.6,1.6)),((1.6,1.6),(1.6,-1.6))]:
        s.win(bseg,0.5,1.35,13.35,15.45,'arch')
    s.pyramid(0,0,1.25,1.25,16.9,18.0,mat='roof')
    for v in (-5.7,-1.9,1.9,5.7):
        s.box(-9.05,-8.35,v-0.5,v+0.5,0.7,1.05,mat='trim')
        s.box(-9.05,-8.35,v-0.5,v+0.5,7.0,7.4,mat='trim')
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m/ridge 10.4m/belfry 18.0m; Overture height 15.0m.',photo_credit="NRHP nomination Text/Photos PDFs (see README)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
