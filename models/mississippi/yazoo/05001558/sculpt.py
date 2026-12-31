#!/usr/bin/env python3
"""Afro-American Sons and Daughters Hospital (05001558), 8th St. and Webster Ave., Yazoo City.
Evidence: 1928 hospital enlarged 1935: one-story brick-veneer, hipped asbestos-shingle roof, originally U-plan around north courtyard, enlarged east to E-plan, main entrance centre rear block facing north into courtyard with modest portico, secondary courtyard doors, emergency/service entrances, 6/6 wood sash singly and in clusters, brick foundation. Nurses' residence at rear non-contributing, not modelled.
MATCH: Score 39.8, dist 0.2m, 1245.5m2, 60.5x32.1m 17-point outline consistent with E/U hospital plan.
Frame: u width 60.5m at -22deg, v depth 32.1m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="05001558"; NAME="Afro-American Sons and Daughters Hospital"; GERS="cb3ea107-51d0-483b-b24a-f0ef70894107"
ANG=-22; EAVE=4.8; TOTAL=7.4; W=60.5; D=32.1
WALL=[0.56, 0.34, 0.26, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.85, 0.83, 0.78, 1]; TEXTURE="brick"
ANCHOR=(-90.40092723, 32.85644911)
FOOTPRINTS=[
 {
  "gersId": "cb3ea107-51d0-483b-b24a-f0ef70894107",
  "version": 4,
  "outline": [
   [
    -90.4009772,
    32.8563173
   ],
   [
    -90.400967,
    32.8563359
   ],
   [
    -90.4006797,
    32.8562243
   ],
   [
    -90.4005495,
    32.8564611
   ],
   [
    -90.4006589,
    32.8565035
   ],
   [
    -90.4007723,
    32.8562974
   ],
   [
    -90.4008408,
    32.856324
   ],
   [
    -90.4007259,
    32.8565329
   ],
   [
    -90.4008364,
    32.8565758
   ],
   [
    -90.4009283,
    32.8564087
   ],
   [
    -90.4010842,
    32.8564692
   ],
   [
    -90.4009902,
    32.85664
   ],
   [
    -90.4010963,
    32.8566812
   ],
   [
    -90.4012056,
    32.8564825
   ],
   [
    -90.4012443,
    32.8564975
   ],
   [
    -90.401279,
    32.8564344
   ],
   [
    -90.4009772,
    32.8563173
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000011000000441c469ca99956c0e03f27ce9b6d40409df17d71a99956c003722e6a9c6d4040f3ea77bca49956c02f4503c2986d404077bb5e9aa29956c0e9656f84a06d40407c163a65a49956c06cb41ce8a16d40402269dc40a69956c02e5338279b6d4040c2b92b60a79956c0d4635b069c6d404040ca3e7ea59956c059b9bcdea26d4040f842b74da79956c0c4c59b46a46d40409e222ccfa89956c04441dfcc9e6d40404f7c105dab9956c0010462c8a06d40400ec1ccd2a99956c004392861a66d4040fcc2d08fab9956c08c8cc4baa76d404036be405aad9956c0548cf337a16d4040368d92fcad9956c08acdc7b5a16d404095641d8eae9956c0ae9575a49f6d4040441c469ca99956c0e03f27ce9b6d4040",-90.40092723,32.85644911)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2,W2,-D2,-D2+11,0,EAVE)           # rear (south) main block
    s.roof_hip(-W2,W2,-D2,-D2+11,EAVE,TOTAL,5.0,over=.4)
    for u0,u1 in ((-W2,-W2+11),(-6,6),(W2-11,W2)):  # three courtyard wings (E-plan)
        s.walls(u0,u1,-D2+11,D2,0,EAVE)
        s.roof_hip(u0,u1,-D2+11,D2,EAVE,7.0,4.6,over=.4)
    Fm=((-6,-D2+11),(6,-D2+11))
    s.win(Fm,.5,1.7,0,3.1,'door')
    for t in (.18,.82): s.win(Fm,t,1.4,1.3,3.7,mat='roof')
    for seg in (((-W2,-D2),(W2,-D2)),):
        for i in range(13): s.win(seg,.06+i*.073,1.15,1.3,3.7,mat='roof')
    for u0,u1 in ((-W2,-W2+11),(W2-11,W2)):
        for t in (.3,.7):
            s.win(((u0,D2),(u1,D2)),t,1.2,1.3,3.7)
            s.win(((u0,-D2+11),(u0,D2)),.5,1.2,1.3,3.7)
            s.win(((u1,D2),(u1,-D2+11)),.5,1.2,1.3,3.7)
    for t in (.25,.75): s.win(((-6,D2),(6,D2)),t,1.2,1.3,3.7)
    s.box(-3.7,3.7,-D2+11,-D2+14.7,3.45,3.68,mat='trim')  # portico entablature
    s.roof_hip(-3.7,3.7,-D2+11,-D2+14.7,3.68,4.55,1.3,over=.25)  # modest central portico
    for u in (-3.3,-1.1,1.1,3.3): s.column(u,-D2+14.35,0,3.45,.17)
    s.band(-W2,W2,-D2,-D2+11,4.45,4.8,mat='trim',off=.07)
    s.chimney(-18,-D2+5,6.2,8.0,.8); s.chimney(18,-D2+5,6.2,8.0,.8)
    s.steps(Fm,.5,w=2.6,top=.45,n=2)

    # Clustered sash on every courtyard/outer elevation + secondary doors
    for u0,u1 in ((-W2,-W2+11),(-6,6),(W2-11,W2)):
        for seg in (((u0,-D2+11),(u0,D2)),((u1,D2),(u1,-D2+11))):
            for t in (.18,.38,.62,.82): s.win(seg,t,1.3,1.2,3.8,mat='roof')
        for t in (.25,.75): s.win(((u0,D2),(u1,D2)),t,1.35,1.2,3.8)
    for u in (-W2+11,W2-11):
        s.win(((u,-D2+11),(u,D2)),.5,1.25,0,3.1,'door')   # secondary courtyard doors
    for u in (-6,6):
        s.win(((u,-D2+11),(u,D2)),.5,1.25,0,3.1,'door')
    s.band(-W2,W2,-D2,-D2+11,0,.55,mat='accent',off=.07)  # brick foundation band
    for u0,u1 in ((-W2,-W2+11),(-6,6),(W2-11,W2)):
        s.band(u0,u1,-D2+11,D2,0,.55,mat='accent',off=.07)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 4.8m/total 7.4m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
