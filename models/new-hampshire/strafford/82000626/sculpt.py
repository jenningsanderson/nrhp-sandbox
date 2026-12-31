#!/usr/bin/env python3
"""Samuel Wyatt House (82000626), 7 Church St. Dover.
Evidence read/viewed: NPS nomination Section 7 + Photos PDF (text+photos).
1835 2-story Greek Revival frame, white clapboard, 6/6 sash; south gabled facade, door at extreme left with sidelights+louvered fan, ridge-roofed portico on two Doric columns, full pediment with centered sash in tympanum; 2-story north ell (kitchen/bedroom), further extension to garage; two chimneys with pointed arched caps + third west chimney. Photos viewed: east elevation long side, ell and garage at rear.
MATCH: Top candidate 372019c3 score31 dist9.0m area196m2 (main+ell+garage extent) accepted assumptive (<=25m, corner Church/Middle convergence). Rejected dfb6d9f8 First Parish Church, 889bb6cb Greek Orthodox, 9d87a691 St Thomas (named churches), aa86de3c neighbour house.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u at 174.8deg.
No procedural generator; explicit dimensions from evidence above."""
import math, sys
from pathlib import Path
REF='82000626'; NAME='Samuel Wyatt House'; GERS='372019c3-b95d-495b-ae83-b0fe42d3fb08'
ANG=174.8; EAVE=6.2; TOTAL=9.0
WALL=[0.94, 0.93, 0.89, 1]; ROOF=[0.25, 0.24, 0.24, 1]; ACCENT=[0.35, 0.38, 0.36, 1]; TEXTURE='clapboard'
ANCHOR=(-70.8749595, 43.191711166666664)
FOOTPRINTS=[
 {'gersId': '372019c3-b95d-495b-ae83-b0fe42d3fb08', 'version': 2, 'outline': [[-70.874941, 43.191727], [-70.875061, 43.191735], [-70.875074, 43.191638], [-70.874882, 43.191625], [-70.874864, 43.191769], [-70.874935, 43.191773], [-70.874941, 43.191727]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000070000007e3b8908ffb751c04e61a5828a9845405340daff00b851c0d13fc1c58a9845401de5603601b851c0de550f9887984540fb761211feb751c04a0c022b87984540a81c93c5fdb751c07db1f7e28b9845400cc85eeffeb751c0bea085048c9845407e3b8908ffb751c04e61a5828a984540',-70.8749595,43.191711166666664)
T,_th=uv_transform(ANG)
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-6,4,-7,3,0,6.2); s.roof_gable(-6,4,-7,3,6.2,9.0,axis='v',over=0.35)
    s.walls(-4,2,3,8.2,0,5.6); s.roof_gable(-4,2,3,8.2,5.6,7.8,axis='v',over=0.3)
    s.walls(-3,3,8.2,8.6,0,2.6)
    F=((-6,-7),(4,-7)); Lf=((-6,3),(-6,-7)); Rt=((4,-7),(4,3))
    s.win(F,0.12,1.15,0.15,2.6,'door'); s.win(F,0.45,0.95,1.0,2.9); s.win(F,0.75,0.95,1.0,2.9)
    s.win(F,0.45,0.95,3.7,5.6); s.win(F,0.75,0.95,3.7,5.6); s.win(F,0.5,0.85,6.9,8.3)
    for t in (0.2,0.5,0.8):
     s.win(Lf,t,0.95,1.0,2.9); s.win(Lf,t,0.95,3.7,5.6); s.win(Rt,t,0.95,1.0,2.9); s.win(Rt,t,0.95,3.7,5.6)
    for t in (0.3,0.7): s.win(((-4,8.2),(2,8.2)),t,0.9,1.0,2.7); s.win(((-4,8.2),(2,8.2)),t,0.9,3.5,5.1)
    s.box(-6.1,-3.7,-8.0,-7.0,2.95,3.2,mat='trim'); s.roof_gable(-6.1,-3.7,-8.0,-7.0,3.2,3.85,axis='v',over=0.12)
    s.column(-5.8,-7.75,0,2.95,0.13); s.column(-4.0,-7.75,0,2.95,0.13)
    s.band(-6,4,-7,3,5.85,6.2,mat='trim',off=0.09); s.band(-6,4,-7,3,0,0.55,mat='accent',off=0.05)
    s.chimney(-1,-3.5,7.4,9.7,0.85,mat='accent'); s.chimney(-1,0.8,7.4,9.7,0.85,mat='accent'); s.chimney(-4.6,5.5,6.2,8.4,0.8,mat='accent')
    s.steps(((-6,-7),(4,-7)),0.12,w=1.7,top=0.3,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.2m/total 9.0m from nomination dimensions/form + photo proportion; no Overture height used.",photo_credit="NRHP nomination Photos PDF")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
