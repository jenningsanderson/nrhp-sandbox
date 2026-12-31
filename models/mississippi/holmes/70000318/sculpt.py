#!/usr/bin/env python3
"""Eureka Masonic College (70000318), On MS 17, Richland.
Evidence: Rob Morris Little Red Schoolhouse: two-story red brick Federal-influenced building documented 60x30 ft (18.3x9.1m), two classrooms downstairs, one room upstairs, fireplaces on east/west walls both floors, wood-shingle roof, reconstructed shutters and stair, restored upper west windows; photos show side-gable brick block with end chimneys and regular sash.
MATCH: Nearest footprint 48.0m (33.7m from published coordinates 32.97361,-89.98639), score 0, but only a 22.4x4.7m/106m2 N-S sliver that cannot cover the documented 18.3x9.1m building; 174m2 and 188m2 houses 136-249m S rejected as roadside houses, not the college. Model built to documented dimensions centred on the nearest footprint anchor; footprint problem flagged, identity assumptive.
Frame: u width 18.3m at 90deg, v depth 9.1m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="70000318"; NAME="Eureka Masonic College"; GERS="d64e170b-66ec-4d4d-95a2-57c6e00e34ca"
ANG=90; EAVE=6.6; TOTAL=9.2; W=18.3; D=9.1
WALL=[0.52, 0.27, 0.2, 1]; ROOF=[0.42, 0.38, 0.34, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-89.98603372, 32.9733949)
FOOTPRINTS=[
 {
  "gersId": "d64e170b-66ec-4d4d-95a2-57c6e00e34ca",
  "version": 4,
  "outline": [
   [
    -89.9860035,
    32.9734945
   ],
   [
    -89.9860544,
    32.9734962
   ],
   [
    -89.9860639,
    32.9732953
   ],
   [
    -89.9860131,
    32.9732936
   ],
   [
    -89.9860035,
    32.9734945
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000758f6cae1a7f56c0fe2ac0779b7c4040ec04ea831b7f56c0e0e302869b7c40400a91c2ab1b7f56c0dd6cbdf0947c40405d7bb0d61a7f56c0fbb37ae2947c4040758f6cae1a7f56c0fe2ac0779b7c4040",-89.98603372,32.9733949)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,D2,0,EAVE)
    s.roof_gable(-W2,W2,-D2,D2,EAVE,TOTAL,axis='u',over=.4)
    for t in (.16,.34,.66,.84):
        s.win(F,t,.95,1.2,3.1); s.win(F,t,.95,4.2,6.1)
    s.win(F,.5,1.3,0,2.8,'door')
    for seg in (Lf,Rt):
        for t in (.3,.7):
            s.win(seg,t,.9,1.2,3.1); s.win(seg,t,.9,4.2,6.1)
    for t in (.2,.4,.6,.8):
        s.win(Bk,t,.95,1.2,3.1); s.win(Bk,t,.95,4.2,6.1)
    for u in (-W2+.7,W2-.7): s.chimney(u,0,7.4,9.9,.85)
    s.band(-W2,W2,-D2,D2,6.3,6.6,mat='trim',off=.07)
    s.steps(F,.5,w=2.0,top=.5,n=2)
    for t in (.16,.34,.66,.84):                          # reconstructed shutters, all front windows
        for d in (-.75,.75):
            s.box(-W2+W*t+d-.16,-W2+W*t+d+.16,D2,D2+.07,1.2,3.1,mat='trim')
            s.box(-W2+W*t+d-.16,-W2+W*t+d+.16,D2,D2+.07,4.2,6.1,mat='trim')
            s.box(-W2+W*t+d-.16,-W2+W*t+d+.16,-D2-.07,-D2,1.2,3.1,mat='trim')
            s.box(-W2+W*t+d-.16,-W2+W*t+d+.16,-D2-.07,-D2,4.2,6.1,mat='trim')
    for seg_u in (-W2,W2):                               # side shutters
        for t in (.3,.7):
            for d in (-.72,.72):
                v=-D2+D*t+d
                s.box(seg_u-.07,seg_u+.07,v-.16,v+.16,1.2,3.1,mat='trim')
                s.box(seg_u-.07,seg_u+.07,v-.16,v+.16,4.2,6.1,mat='trim')
    s.box(-1.25,-1.02,D2,D2+1.15,0,.85,mat='trim')      # reconstructed stair cheeks
    s.box(1.02,1.25,D2,D2+1.15,0,.85,mat='trim')
    s.box(-.95,.95,D2,D2+.14,2.8,3.25,mat='trim')       # door transom/surround
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 6.6m/total 9.2m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
