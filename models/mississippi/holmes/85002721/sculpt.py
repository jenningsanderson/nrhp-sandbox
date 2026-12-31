#!/usr/bin/env python3
"""Clifton Plantation House (85002721), Off MS 12, Howard.
Evidence: C.1850 1.5-story frame Greek Revival plantation house on brick piers, low pyramidal roof, three-sided undercut gallery, gabled dormers on all elevations, five-bay facade with paired 6/6 windows either side of central double-leaf entry with transom/sidelights, eight boxed battered gallery pillars front and four each side, rear kitchen/bath additions.
MATCH: Nearest footprint 50.7m E, 541.5m2, 30.2x20.9m, omitted from top-score candidates; large outline consistent with house plus three-sided gallery and rear additions. 384.1m2 footprint 67.9m SE rejected as farther. Assumptive identity and merged gallery/additions flagged.
Frame: u width 30.2m at -22deg, v depth 20.9m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="85002721"; NAME="Clifton Plantation House"; GERS="50d385a1-4bc4-4094-9f08-c085675a6f5e"
ANG=-22; EAVE=4.9; TOTAL=8.6; W=30.2; D=20.9
WALL=[0.87, 0.85, 0.79, 1]; ROOF=[0.44, 0.43, 0.41, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE="wood"
ANCHOR=(-90.18412672, 33.13222927)
FOOTPRINTS=[
 {
  "gersId": "50d385a1-4bc4-4094-9f08-c085675a6f5e",
  "version": 4,
  "outline": [
   [
    -90.184018,
    33.1323002
   ],
   [
    -90.1842477,
    33.1323917
   ],
   [
    -90.184344,
    33.1322221
   ],
   [
    -90.184052,
    33.1321058
   ],
   [
    -90.1840182,
    33.1321655
   ],
   [
    -90.1840804,
    33.1321903
   ],
   [
    -90.184018,
    33.1323002
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000700000005f86ef3c68b56c08c208436ef9040403f77ddb6ca8b56c084e11236f2904040afcdc64acc8b56c07ba75da7ec904040db300a82c78b56c0534ec5d7e89040409ab745f4c68b56c06a1492ccea9040406a7528f9c78b56c099ac9b9ceb90404005f86ef3c68b56c08c208436ef904040",-90.18412672,33.13222927)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.box(-11,11,-7.5,7.5,0,.9,mat='accent')
    s.walls(-9.5,9.5,-6,5,.9,EAVE)
    s.pyramid(0,-.5,12.6,9.2,EAVE,TOTAL,mat='roof')
    s.walls(-7,7,-D2,-6,.9,4.2)                 # rear additions
    s.roof_gable(-7,7,-D2,-6,4.2,6.0,axis='u',over=.3)
    Fm=((-9.5,5),(9.5,5))
    for t in (.14,.3,.7,.86): s.win(Fm,t,1.35,1.5,3.9)
    s.win(Fm,.5,1.7,.9,3.7,'door')
    for seg in (((-9.5,-6),(-9.5,5)),((9.5,5),(9.5,-6))):
        for t in (.3,.7): s.win(seg,t,1.1,1.5,3.9)
    for t in (.25,.5,.75): s.win(((-9.5,-6),(9.5,-6)),t,1.0,1.5,3.8)
    # Undercut gallery roof/entablature tying the pillars to the main roof
    s.roof_shed_v(-12.5,12.5,4.6,8.0,5.25,4.72,over=.1)
    s.roof_shed_u(-12.5,-9.2,-6.2,8.0,4.72,5.25,over=.1)
    s.roof_shed_u(9.2,12.5,-6.2,8.0,5.25,4.72,over=.1)
    s.box(-12.5,12.5,7.55,8.0,4.42,4.72,mat='trim')     # gallery entablature
    s.box(-12.5,-12.05,-6.2,8.0,4.42,4.72,mat='trim'); s.box(12.05,12.5,-6.2,8.0,4.42,4.72,mat='trim')
    for i in range(8):                                   # eight battered boxed pillars, front
        u=-11+i*3.14
        s.box(u-.34,u+.34,6.88,7.56,.9,1.7,mat='trim'); s.box(u-.24,u+.24,6.98,7.46,1.7,4.42,mat='trim')
    for v in (-4,-.5,3,6.5):                            # four each side
        for u in (-11.8,11.8):
            s.box(u-.34,u+.34,v-.34,v+.34,.9,1.7,mat='trim'); s.box(u-.24,u+.24,v-.24,v+.24,1.7,4.42,mat='trim')
    for u in (-5.5,0,5.5): s.dormer(u,7.1,'N',5.35,w=1.65,h=1.75,depth=1.9)
    s.dormer(0,-7.1,'S',5.35,w=1.65,h=1.75,depth=1.9)
    s.dormer(-10.6,-.5,'W',5.35,w=1.5,h=1.65,depth=1.8)
    s.dormer(10.6,-.5,'E',5.35,w=1.5,h=1.65,depth=1.8)
    for t in (.14,.3,.7,.86):                            # paired 6/6 read + shutters
        s.win(Fm,t+.028,1.0,1.5,3.9)
        for d in (-1.05,1.05): s.box(-9.5+19*t+d-.17,-9.5+19*t+d+.17,5,5.08,1.5,3.9,mat='accent')
    s.chimney(-4,-1,7.2,9.2,.7); s.chimney(4,-1,7.2,9.2,.7)
    s.steps(((-11,7.5),(11,7.5)),.5,w=2.8,top=.9,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.9m/total 8.6m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
