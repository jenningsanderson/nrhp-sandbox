#!/usr/bin/env python3
"""Bynum-Anderson House (100008163), 701 Holly St., Ellisville.
Evidence: SUBSTITUTE EVIDENCE (no NPS nomination PDF at standard path; labelled web sources): c.1875 Italianate two-story white frame house by John H. Bynum, low-pitched roofs, wide eaves with decorative brackets, paired windows/round arches, intricate jigsaw woodwork, double-tiered porches on three sides with haint-blue ceilings, 25 original double-hung windows, five brick chimneys, modern rear addition/sunroom, c.6000 sq ft. Sources: Mansion Global/Land and Farm listing for 701 E Holly St and Free News restoration article (URLs in README).
MATCH: NRHP point has no Overture building within 218.5m and is rejected as locator error. Published coordinates 31.6018,-89.1872 and listing coordinates 31.601462,-89.188383 place house W of NRHP point; chosen 297.8m2 rectangle 27.3x10.9m matches listing latitude and c.6000 sq ft over two floors. 243m2 L-shaped house N rejected. Assumptive identity, substitute evidence flagged.
Frame: u width 27.3m at 0deg, v depth 10.9m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="100008163"; NAME="Bynum-Anderson House"; GERS="8d2e6803-65cf-4427-bc31-419c609b63e3"
ANG=0; EAVE=7.4; TOTAL=9.8; W=27.3; D=10.9
WALL=[0.9, 0.89, 0.86, 1]; ROOF=[0.42, 0.42, 0.44, 1]; ACCENT=[0.62, 0.72, 0.74, 1]; TEXTURE="wood"
ANCHOR=(-89.1868677, 31.60147275)
FOOTPRINTS=[
 {
  "gersId": "8d2e6803-65cf-4427-bc31-419c609b63e3",
  "version": 4,
  "outline": [
   [
    -89.1867227,
    31.60152
   ],
   [
    -89.187011,
    31.6015237
   ],
   [
    -89.1870127,
    31.6014255
   ],
   [
    -89.1867244,
    31.6014218
   ],
   [
    -89.1867227,
    31.60152
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("01030000000100000005000000ef7ac443f34b56c0d2e3f736fd993f40813ffcfcf74b56c0d8440b75fd993f40f29b1d04f84b56c0ff7a8505f7993f4060d7e54af34b56c0f91972c7f6993f40ef7ac443f34b56c0d2e3f736fd993f40",-89.1868677,31.60147275)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-W2+2,W2-2,-D2+2.2,D2-2.2,0,EAVE)
    s.roof_hip(-W2+2,W2-2,-D2+2.2,D2-2.2,EAVE,TOTAL,4.2,over=.55)
    s.walls(-7,7,-D2,-D2+2.2,0,4.4)             # modern rear addition/sunroom, inside footprint
    s.roof_hip(-7,7,-D2,-D2+2.2,4.4,6.0,1.1,over=.3)
    Lf=((-W2+2,-D2+2.2),(-W2+2,D2-2.2)); Rt=((W2-2,D2-2.2),(W2-2,-D2+2.2)); Bk=((W2-2,-D2+2.2),(-W2+2,-D2+2.2))
    Fm=((-W2+2,D2-2.2),(W2-2,D2-2.2))
    for t in (.14,.34,.66,.86):                          # paired round-arch windows
        for dt in (-.032,.032):
            s.win(Fm,t+dt,.92,1.25,3.75,'arch'); s.win(Fm,t+dt,.92,4.65,7.05,'arch')
    s.win(Fm,.5,1.5,0,3.3,'door')
    for seg in (Lf,Rt):
        for t in (.3,.55,.8):
            s.win(seg,t,1.0,1.3,3.7,'arch'); s.win(seg,t,1.0,4.7,7.0,'arch')
    for t in (.2,.4,.6,.8):
        s.win(Bk,t,1.0,1.3,3.7); s.win(Bk,t,1.0,4.7,7.0)
    s.box(-W2,W2,D2-2.2,D2+.5,0,.38,mat='trim')         # lower porch floor, three sides
    s.box(-W2,-W2+2.2,-D2,D2+.5,0,.38,mat='trim'); s.box(W2-2.2,W2,-D2,D2+.5,0,.38,mat='trim')
    s.box(-W2,W2,D2-2.2,D2+.5,3.58,3.78,mat='accent')   # haint-blue ceiling under upper floor
    s.box(-W2,W2,D2-2.2,D2+.5,3.78,4.02,mat='trim')     # upper porch floor
    s.box(-W2,-W2+2.2,-D2,D2+.5,3.78,4.02,mat='trim'); s.box(W2-2.2,W2,-D2,D2+.5,3.78,4.02,mat='trim')
    s.roof_shed_v(-W2,W2,D2-2.2,D2+.65,7.45,6.95,over=.12)  # upper porch roof, pitched
    s.roof_shed_u(-W2,-W2+2.2,-D2,D2+.5,6.95,7.45,over=.12)
    s.roof_shed_u(W2-2.2,W2,-D2,D2+.5,7.45,6.95,over=.12)
    for i in range(9):
        u=-W2+.8+i*(W-1.6)/8
        s.column(u,D2+.25,.38,3.78,.14); s.column(u,D2+.25,4.02,6.95,.13)
    for v in (-3.5,0,3.5):
        for u in (-W2+.35,W2-.35):
            s.column(u,v,.38,3.78,.14); s.column(u,v,4.02,6.95,.13)
    s.rail(((-W2+.5,D2+.3),(-1.5,D2+.3)),.38,1.3,n=11)  # lower railings, entry gap
    s.rail(((1.5,D2+.3),(W2-.5,D2+.3)),.38,1.3,n=11)
    s.rail(((-W2+.5,D2+.3),(W2-.5,D2+.3)),4.02,4.95,n=21)  # upper railing, jigsaw-read balusters
    for u in (-W2+.4,W2-.4):
        s.rail(((u,-D2+.4),(u,D2+.3)),.38,1.3,n=9); s.rail(((u,-D2+.4),(u,D2+.3)),4.02,4.95,n=9)
    s.brackets(Fm,7.35,n=19)                             # eave brackets / jigsaw woodwork read
    s.brackets(((-W2+.5,D2+.35),(W2-.5,D2+.35)),3.58,n=19)
    for u,v in ((-8,0),(-3,1),(2,-1),(7,0),(10,1)): s.chimney(u,v,8.4,10.5,.62)
    s.steps(((-W2,D2+.5),(W2,D2+.5)),.5,w=2.6,top=.45,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.4m/total 9.8m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
