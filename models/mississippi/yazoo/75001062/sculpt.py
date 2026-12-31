#!/usr/bin/env python3
"""Ricks Memorial Library (75001062), 310 N. Main St., Yazoo City.
Evidence: 1900 Beaux Arts Classicism library, hydraulic pressed brick, terra-cotta trim, tin roof, central two-story pavilion with attenuated pilasters, entablature and Adamesque swags, slightly projecting central bay with cartouche/consoles, single-story semicircular portico of paired Tuscan Indiana-stone columns with balustrade, single-story wings flanking symmetrically, arched windows/door, large apsidal rear projection, 1/1 sash, 1970 single-story addition northwest.
MATCH: Published coordinates 32.84861,-90.41194 fall inside this 1183.7m2 footprint (score 27.1, dist 12.9m from NRHP point); 1106.7m2 footprint 10.3m N rejected as neighbouring institutional block. Footprint is oversize/merged for the 'not large' library; pavilion/wings/apse modelled within it and problem flagged.
Frame: u width 33.5m at -90deg, v depth 30m, front facade at +v.
Anchor = footprint ring vertex-mean, never NRHP point. No procedural generator;
explicit dimensions from evidence above. Status held; stage-5 fix round pending re-judge."""
import math, sys
from pathlib import Path
REF="75001062"; NAME="Ricks Memorial Library"; GERS="13e293a4-f248-49f4-bac3-da30857e97d1"
ANG=-90; EAVE=7.6; TOTAL=10.2; W=33.5; D=30
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.45, 0.46, 0.48, 1]; ACCENT=[0.84, 0.8, 0.72, 1]; TEXTURE="brick"
ANCHOR=(-90.41193095, 32.84862648)
FOOTPRINTS=[
 {
  "gersId": "13e293a4-f248-49f4-bac3-da30857e97d1",
  "version": 4,
  "outline": [
   [
    -90.4120218,
    32.8486785
   ],
   [
    -90.4120861,
    32.8487006
   ],
   [
    -90.4121886,
    32.8484903
   ],
   [
    -90.4118556,
    32.8483757
   ],
   [
    -90.4118085,
    32.8484721
   ],
   [
    -90.4118338,
    32.8484808
   ],
   [
    -90.4117148,
    32.8487249
   ],
   [
    -90.4119088,
    32.8487917
   ],
   [
    -90.411921,
    32.8487666
   ],
   [
    -90.4119705,
    32.8487836
   ],
   [
    -90.4120218,
    32.8486785
   ]
  ]
 }
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb("0103000000010000000b0000004d0faf905e9a56c0bf28417fa16c4040b7a8609e5f9a56c03c8ca438a26c40402d324b4c619a56c093bc84549b6c40402a2b97d75b9a56c04d1c2f93976c4040c0ed09125b9a56c0c388d8bb9a6c4040cb98277c5b9a56c057a4d3049b6c4040de510889599a56c083667c04a36c4040d13bbab65c9a56c0e14ed834a56c404048e2e5e95c9a56c0f3774a62a46c4040ac1a84b95d9a56c0c9b0e5f0a46c40404d0faf905e9a56c0bf28417fa16c4040",-90.41193095,32.84862648)
T,_th=uv_transform(ANG)
W2=W/2; D2=D/2
F=((-W2,D2),(W2,D2)); Bk=((W2,-D2),(-W2,-D2)); Lf=((-W2,-D2),(-W2,D2)); Rt=((W2,D2),(W2,-D2))
def build():
    s=UVSculptor(PTS,T,_th)
    s.walls(-7,7,-9,9,0,EAVE)                   # central two-story pavilion
    s.roof_hip(-7,7,-9,9,EAVE,TOTAL,5.5,over=.4)
    for u0,u1 in ((-W2,-7),(7,W2)):              # single-story wings
        s.walls(u0,u1,-7,7,0,5.0)
        s.roof_hip(u0,u1,-7,7,5.0,6.8,4.0,over=.35)
    s.cyl(0,-11.5,5.2,0,5.6,mat='wall',seg=14)   # apsidal rear projection
    s.cone(0,-11.5,5.7,5.6,7.6,mat='roof',seg=14)
    s.walls(W2-8,W2,-13,-7,0,4.2)                # 1970 NW addition (u+ = north)
    s.box(W2-8,W2,-13,-7,4.2,4.45,mat='roof')
    Fm=((-7,9),(7,9))
    s.win(Fm,.5,1.8,0,3.6,'arch')
    for t in (.2,.8):
        s.win(Fm,t,1.2,1.2,3.8,'arch'); s.win(Fm,t,1.2,4.8,7.0,'arch')
    s.win(Fm,.5,1.3,4.8,7.0,'arch')
    for u0,u1 in ((-W2,-7),(7,W2)):
        for t in (.2,.4,.6,.8): s.win(((u0,7),(u1,7)),t,1.2,1.2,3.9,'arch')
        for t in (.3,.7): s.win(((u0,-7),(u1,-7)),t,1.1,1.2,3.8,'arch')
    for t in (.3,.5,.7): s.win(((-7,-9),(7,-9)),t,1.1,4.8,7.0,'arch')
    s.cyl(0,9.4,4.75,3.95,4.45,mat='trim',seg=18)  # semicircular portico entablature
    s.cyl(0,9.4,4.45,4.45,4.72,mat='roof',seg=18)  # portico roof
    _pts=[]
    for a in range(-75,76,25):                           # paired Tuscan columns on the semicircle
        import math as _m
        for _r in (4.35,3.65):
            s.column(_r*_m.sin(_m.radians(a)),9.4+_r*_m.cos(_m.radians(a)),0,3.95,.21)
        _pts.append((4.35*_m.sin(_m.radians(a)),9.4+4.35*_m.cos(_m.radians(a))))
    for _i in range(len(_pts)-1):                        # balustrade following the arc
        s.rail((_pts[_i],_pts[_i+1]),4.72,5.55,n=4)
    s.band(-7,7,-9,9,7.0,7.6,mat='accent',off=.13)      # terra-cotta entablature
    s.brackets(Fm,7.0,n=13)
    for u in (-6.4,-3.4,3.4,6.4):                       # attenuated pilasters
        s.box(u-.24,u+.24,9,9.2,0,7.0,mat='accent')
        s.box(u-.36,u+.36,9,9.26,6.55,7.0,mat='trim')
    for u in (-4.9,4.9): s.win(Fm,.5+u/14,.85,5.9,6.7,'disc')  # Adamesque swag medallions
    s.box(-1.25,1.25,9,9.24,5.95,7.0,mat='accent')      # cartouche panel
    s.win(Fm,.5,.95,6.15,6.85,'disc')
    for u0,u1 in ((-W2,-7),(7,W2)):                      # wing pilasters + entablature
        s.band(u0,u1,-7,7,4.55,5.0,mat='accent',off=.1)
        for t in (.2,.4,.6,.8):
            u=u0+(u1-u0)*t; s.box(u-.85,u-.62,7,7.16,0,4.55,mat='accent')
    s.steps(((-7,12.6),(7,12.6)),.5,w=3.2,top=.5,n=2)
    return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,"Eave 7.6m/total 10.2m from nomination form/photo proportion/footprint; Overture height not relied on.",photo_credit="NRHP nomination Text/Photos PDF (see README evidence label)")
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
