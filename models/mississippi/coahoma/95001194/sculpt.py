#!/usr/bin/env python3
"""Yazoo and Mississippi Valley Passenger Depot (95001194), Bounded by N. Edwards, Sharkey and Issaquena Aves., and the ICRR main track, Clarksdale.
Evidence: 1926-27 one-story brick depot in three sections separated by two open breezeways with molded arches/cornices, multi-gabled roofs concealed by peaked/stepped parapet gables, cast-concrete coping, round-arched louvered gable ventilators, soldier-course frieze, concrete belt course/foundation, east freight/baggage section, central waiting/ticket section with observation bay south, west dining/office section, 3/1 sash, freight doors.
MATCH: Nearest footprint, score 28.1, dist 11.9m, 1731.9m2, 103.8x17.0m ENE-WSW; three sections/breezeways modelled within merged footprint. Assumptive flagged.
Frame: u width 103.8m at -152deg, v depth 17.0m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="95001194"; NAME="Yazoo and Mississippi Valley Passenger Depot"; GERS="2f2f15b6-1358-4b56-89d0-4d28aaaabe9c"
ANG=-152; EAVE=5.4; TOTAL=7.8; W=103.8; D=17.0
WALL=[0.56, 0.34, 0.26, 1]; ROOF=[0.4, 0.4, 0.42, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-90.57107142, 34.2010799)
FOOTPRINTS=[
 {
  "gersId": "2f2f15b6-1358-4b56-89d0-4d28aaaabe9c",
  "version": 2,
  "outline": [
   [
    -90.5706097,
    34.2013436
   ],
   [
    -90.5716182,
    34.2009701
   ],
   [
    -90.5715712,
    34.2008833
   ],
   [
    -90.5715824,
    34.2008792
   ],
   [
    -90.5715545,
    34.2008276
   ],
   [
    -90.5705205,
    34.20121
   ],
   [
    -90.5705504,
    34.2012653
   ],
   [
    -90.5705645,
    34.2012601
   ],
   [
    -90.5706097,
    34.2013436
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000009000000f2118cde84a456c024a188a0c519414019b3806495a456c0a77c6363b919414078d55e9f94a456c002e8418bb619414007be58ce94a456c02c39dd68b61941406d58535994a456c02c1103b8b4194140a54c6a6883a456c068d0d03fc1194140102ed3e583a456c0eaa8b40fc31941408df0f62084a456c0aebe15e4c2194140f2118cde84a456c024a188a0c5194140",-90.57107142,34.2010799)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    for u0,u1 in ((-W2,-20),(-13,13),(20,W2)):
        s.walls(u0,u1,-D2,D2,0,EAVE)
        s.roof_gable(u0,u1,-D2,D2,EAVE,TOTAL,axis='u',over=.35)
    for u0,u1 in ((-20,-13),(13,20)):            # open breezeways
        s.roof_gable(u0,u1,-D2+1,D2-1,4.6,6.2,axis='u',over=.25)
    for u0,u1 in ((-W2,-20),(20,W2)):
        for t in (.18,.5,.82): s.win(((u0,D2),(u1,D2)),t,3.0,0,3.9,'door')
        for t in (.34,.66): s.win(((u0,D2),(u1,D2)),t,1.1,2.0,4.2)
    Fm=((-13,D2),(13,D2))
    for t in (.16,.36,.64,.84): s.win(Fm,t,1.25,1.3,4.1)
    s.win(Fm,.5,1.7,0,3.6,'door')
    for t in (.1,.3,.5,.7,.9): s.win(Bk,t,1.2,1.3,4.1)
    for u in (-W2+2,-22,0,22,W2-2):              # stepped parapet gables, BOTH long fronts
        for _v0,_v1,_seg in ((D2,D2+.38,((u-2.4,D2+.38),(u+2.4,D2+.38))),
                             (-D2-.38,-D2,((u+2.4,-D2-.38),(u-2.4,-D2-.38)))):
            s.box(u-3.1,u+3.1,_v0,_v1,EAVE,6.75,mat='wall')   # conceals the gabled roof
            s.box(u-1.9,u+1.9,_v0,_v1,6.75,7.65,mat='wall')
            s.box(u-.95,u+.95,_v0,_v1,7.65,8.25,mat='trim')   # cast-concrete coping
            s.win(_seg,.5,.9,5.85,6.95,'arch')                # round-arch louvered vent
    s.band(-W2,W2,-D2,D2,4.95,5.4,mat='trim',off=.08)
    s.band(-W2,W2,-D2,D2,4.55,4.95,mat='accent',off=.06)  # soldier-course frieze
    s.band(-W2,W2,-D2,D2,.75,1.1,mat='trim',off=.07)      # concrete belt course
    for _u0,_u1 in ((-20,-13),(13,20)):                    # breezeway arches, molded cornices
        for _v in (D2-1,-D2+1):
            s.seg((_u0,_v),(_u1,_v),3.2,4.35,mat='wall')
            s.win(((_u0,_v),(_u1,_v)),.5,3.4,.1,3.75,'arch')
            s.box(_u0-.25,_u1+.25,_v-.2,_v+.2,4.35,4.62,mat='trim')
    s.cyl(0,D2+.8,2.6,0,4.6,mat='wall',seg=8)    # observation bay
    s.cone(0,D2+.8,3.0,4.6,5.9,mat='roof',seg=8)
    for u in (-16.5,16.5):
        for v in (-D2+1.2,D2-1.2): s.column(u,v,0,4.6,.18)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 5.4m/total 7.8m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
