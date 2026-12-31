#!/usr/bin/env python3
"""Newell Rogers House (87000604), 706 N. Sixth Ave., Laurel.
Evidence: 1909 two-story eclectic Neo-Classical/Mediterranean, poured-concrete walls with tinted cement coating, full basement/finished attic, gabled tile roof, outside-end chimneys, wide bracketed eaves, three-bay east facade, stucco belt courses, centre entry porch with wrought-iron panel columns/balcony, double-leaf glazed doors/semicircular light, keystoned surround, 8/8 and 6/6 sash with shutters, quarter-round attic windows flanking chimneys, two-story south side porch with Tuscan lower columns/wrought-iron upper, rear latticed porch.
MATCH: Score 38.0, dist 2.0m, 246.0m2, 23.1x11.9m N-S long axis; adjacent 318.5m2 building N rejected as carriage house/other. Assumptive margin flagged.
Frame: u width 23.1m at -90deg, v depth 11.9m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="87000604"; NAME="Newell Rogers House"; GERS="4a6fbaa9-b08d-4c74-bc85-5c19e7e7a95d"
ANG=-90; EAVE=7.2; TOTAL=10.8; W=23.1; D=11.9
WALL=[0.82, 0.78, 0.7, 1]; ROOF=[0.5, 0.34, 0.26, 1]; ACCENT=[0.88, 0.85, 0.78, 1]; TEXTURE="stucco"
ANCHOR=(-89.13351877, 31.69699873)
FOOTPRINTS=[
 {
  "gersId": "4a6fbaa9-b08d-4c74-bc85-5c19e7e7a95d",
  "version": 4,
  "outline": [
   [
    -89.1334847,
    31.6969707
   ],
   [
    -89.1334579,
    31.6969701
   ],
   [
    -89.1334535,
    31.6971298
   ],
   [
    -89.1335795,
    31.6971323
   ],
   [
    -89.1335839,
    31.6969703
   ],
   [
    -89.1335517,
    31.6969697
   ],
   [
    -89.133553,
    31.6969241
   ],
   [
    -89.133486,
    31.6969228
   ],
   [
    -89.1334847,
    31.6969707
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("010300000001000000090000000c4169038b4856c02ec5faab6cb23f4024f900938a4856c034cae9a16cb23f405a828c808a4856c028113c1977b23f40a0fa07918c4856c03a7c2d4377b23f406b717ca38c4856c087c844a56cb23f40d0f46d1c8c4856c08dcd339b6cb23f4018d2e1218c4856c0534b299e69b23f40541edd088b4856c035d6598869b23f400c4169038b4856c02ec5faab6cb23f40",-89.13351877,31.69699873)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.box(-W2,W2,-D2,D2,0,1.0,mat='accent')
    s.walls(-W2+2.4,W2,-D2,D2-2.0,1.0,EAVE)  # south porch inside footprint
    s.roof_gable(-W2+2.4,W2,-D2,D2-2.0,EAVE,TOTAL,axis='u',over=.65)
    Lf=((-W2+2.4,-D2),(-W2+2.4,D2-2.0)); Rt=((W2,D2-2.0),(W2,-D2)); Bk=((W2,-D2),(-W2+2.4,-D2))
    Fm=((-W2+2.4,D2-2.0),(W2,D2-2.0))
    for t in (.18,.82):
        s.win(Fm,t,1.15,1.8,4.2); s.win(Fm,t,1.15,5.0,7.0)
    s.win(Fm,.5,1.7,1.0,4.0,'door'); s.win(Fm,.5,1.2,5.0,7.0)
    for seg in (Lf,Rt):
        for t in (.3,.65):
            s.win(seg,t,1.0,1.8,4.1); s.win(seg,t,1.0,5.0,7.0)
        s.win(seg,.5,.7,7.9,8.6,'disc')
    for t in (.2,.4,.6,.8):
        s.win(Bk,t,1.0,1.8,4.1); s.win(Bk,t,1.0,5.0,7.0)
    s.box(-1.4,3.8,D2-2.0,D2+.7,4.35,4.62,mat='trim')   # entry porch/balcony at facade centre
    for u in (-1.1,3.5):
        s.column(u,D2+.42,1.0,4.35,.1); s.column(u,D2+.42,4.62,6.95,.09)  # wrought-iron panel columns
    s.rail(((-1.3,D2+.58),(3.7,D2+.58)),4.62,5.55,n=11)
    s.box(1.02,1.38,D2-2.0,D2-1.84,4.0,4.5,mat='trim')  # keystone over entry (facade centre u=1.2)
    s.win(Fm,.5,.95,4.05,4.75,'arch')                    # semicircular light
    for t in (.18,.82):
        for d in (-.85,.85):
            u=-W2+2.4+(W-2.4)*t+d
            s.box(u-.17,u+.17,D2-2.0,D2-1.92,1.8,4.2,mat='accent')
            s.box(u-.17,u+.17,D2-2.0,D2-1.92,5.0,7.0,mat='accent')
    # South two-story porch inside the footprint (u- = south)
    s.box(-W2,-W2+2.4,-D2+1,D2-1,0,1.0,mat='accent')
    s.box(-W2,-W2+2.4,-D2+1,D2-1,3.9,4.18,mat='trim')   # upper porch floor
    s.roof_shed_u(-W2-.15,-W2+2.4,-D2+1,D2-1,6.85,7.3,over=.1)
    for v in (-3.6,-1.2,1.2,3.6):
        s.column(-W2+.35,v,1.0,3.9,.18)                  # Tuscan lower columns
        s.column(-W2+.35,v,4.18,6.85,.09)                # wrought-iron upper
    s.rail(((-W2+.3,-D2+1.2),(-W2+.3,D2-1.2)),1.0,1.92,n=13)
    s.rail(((-W2+.3,-D2+1.2),(-W2+.3,D2-1.2)),4.18,5.1,n=13)
    s.band(-W2+2.4,W2,-D2,D2-2.0,4.55,4.85,mat='trim',off=.07)  # belt courses
    s.band(-W2+2.4,W2,-D2,D2-2.0,6.85,7.12,mat='trim',off=.07)
    s.brackets(Fm,7.05,n=13)
    for u in (-W2+2.7,W2-.3): s.chimney(u,-1,6.4,11.3,.85)
    s.steps(Fm,.5,w=2.6,top=1.0,n=3)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.2m/total 10.8m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
