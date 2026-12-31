#!/usr/bin/env python3
"""Wilson, Woodrow, School (12000881), 315 N. University Dr., Fargo.
Evidence read/viewed 2026-12-30: 1917 Collegiate Gothic school, 3 stories, reddish wire-cut Flemish-bond brick, creamy limestone coved cornice/belt courses and entrance ornament, flat parapet, symmetrical west front in 3 bays with two entrances, tall classroom windows; Section 7 + drawings viewed.
Match: held: reassigned to named Woodrow Apartments west (historic school) footprint, GIS point ~85m N in housing; east footprint is new apartment wing, excluded. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-l); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='12000881'; NAME='Wilson, Woodrow, School'; GERS='ab98b60f-2cf6-4854-817d-ef902100337f'
ANG=0; EAVE=12.0; TOTAL=13.2
WALL=[0.52, 0.3, 0.24, 1]; ROOF=[0.35, 0.33, 0.31, 1]; ACCENT=[0.85, 0.82, 0.74, 1]; TEXTURE='brick'
ANCHOR=(-96.7977152888889,46.87998334444444)
FOOTPRINTS=[{"gersId": 'ab98b60f-2cf6-4854-817d-ef902100337f', "version": 1, "outline": [[-96.7976722, 46.8798019], [-96.7976721, 46.8799005], [-96.7975996, 46.8799005], [-96.7975995, 46.8801715], [-96.7976675, 46.8801712], [-96.7976678, 46.8802043], [-96.7979418, 46.880205], [-96.7979446, 46.879748], [-96.7976725, 46.8797472], [-96.7976722, 46.8798019]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000a0000006afbb20f0d3358c0b5ba41599d704740a09b470f0d3358c0f59d5f94a07047405f5331df0b3358c0f59d5f94a070474095f3c5de0b3358c086afaf75a97047404165fcfb0c3358c0c7702b73a9704740a0843efd0c3358c03826d588aa70474021c77b7a113358c04963b48eaa70474044413a86113358c0575c1c959b704740ca1af5100d3358c0b05f668e9b7047406afbb20f0d3358c0b5ba41599d704740',-96.7977152888889,46.87998334444444)
T,_th=uv_transform(ANG)
UV=PTS
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.06),X(0.94),Y(0.04),Y(0.96),0,EAVE)
    s.box(X(0.06),X(0.94),Y(0.04),Y(0.96),EAVE,EAVE+0.45,mat='roof')
    
def identity(s):
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.125,1.3,1.0,3.4,'rect')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.375,1.3,1.0,3.4,'rect')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.625,1.3,1.0,3.4,'rect')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.875,1.3,1.0,3.4,'rect')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.125,1.3,4.4,7.0,'rect')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.375,1.3,4.4,7.0,'rect')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.625,1.3,4.4,7.0,'rect')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.875,1.3,4.4,7.0,'rect')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.125,1.3,8.0,10.6,'rect')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.375,1.3,8.0,10.6,'rect')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.625,1.3,8.0,10.6,'rect')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.875,1.3,8.0,10.6,'rect')
    s.win(((X(0.94),Y(0.96)),(X(0.06),Y(0.96))),0.125,1.3,1.0,3.4,'rect')
    s.win(((X(0.94),Y(0.96)),(X(0.06),Y(0.96))),0.375,1.3,1.0,3.4,'rect')
    s.win(((X(0.94),Y(0.96)),(X(0.06),Y(0.96))),0.625,1.3,1.0,3.4,'rect')
    s.win(((X(0.94),Y(0.96)),(X(0.06),Y(0.96))),0.875,1.3,1.0,3.4,'rect')
    s.win(((X(0.94),Y(0.96)),(X(0.06),Y(0.96))),0.125,1.3,4.4,7.0,'rect')
    s.win(((X(0.94),Y(0.96)),(X(0.06),Y(0.96))),0.375,1.3,4.4,7.0,'rect')
    s.win(((X(0.94),Y(0.96)),(X(0.06),Y(0.96))),0.625,1.3,4.4,7.0,'rect')
    s.win(((X(0.94),Y(0.96)),(X(0.06),Y(0.96))),0.875,1.3,4.4,7.0,'rect')
    s.win(((X(0.94),Y(0.96)),(X(0.06),Y(0.96))),0.125,1.3,8.0,10.6,'rect')
    s.win(((X(0.94),Y(0.96)),(X(0.06),Y(0.96))),0.375,1.3,8.0,10.6,'rect')
    s.win(((X(0.94),Y(0.96)),(X(0.06),Y(0.96))),0.625,1.3,8.0,10.6,'rect')
    s.win(((X(0.94),Y(0.96)),(X(0.06),Y(0.96))),0.875,1.3,8.0,10.6,'rect')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.071,1.3,1.0,3.4,'rect')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.214,1.3,1.0,3.4,'rect')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.357,1.3,1.0,3.4,'rect')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.500,1.3,1.0,3.4,'rect')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.643,1.3,1.0,3.4,'rect')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.786,1.3,1.0,3.4,'rect')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.929,1.3,1.0,3.4,'rect')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.071,1.3,4.4,7.0,'rect')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.214,1.3,4.4,7.0,'rect')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.357,1.3,4.4,7.0,'rect')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.500,1.3,4.4,7.0,'rect')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.643,1.3,4.4,7.0,'rect')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.786,1.3,4.4,7.0,'rect')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.929,1.3,4.4,7.0,'rect')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.071,1.3,8.0,10.6,'rect')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.214,1.3,8.0,10.6,'rect')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.357,1.3,8.0,10.6,'rect')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.500,1.3,8.0,10.6,'rect')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.643,1.3,8.0,10.6,'rect')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.786,1.3,8.0,10.6,'rect')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.96))),0.929,1.3,8.0,10.6,'rect')
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.071,1.3,1.0,3.4,'rect')
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.214,1.3,1.0,3.4,'rect')
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.357,1.3,1.0,3.4,'rect')
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.643,1.3,1.0,3.4,'rect')
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.786,1.3,1.0,3.4,'rect')
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.929,1.3,1.0,3.4,'rect')
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.071,1.3,4.4,7.0,'rect')
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.214,1.3,4.4,7.0,'rect')
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.357,1.3,4.4,7.0,'rect')
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.500,1.3,4.4,7.0,'rect')
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.643,1.3,4.4,7.0,'rect')
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.786,1.3,4.4,7.0,'rect')
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.929,1.3,4.4,7.0,'rect')
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.071,1.3,8.0,10.6,'rect')
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.214,1.3,8.0,10.6,'rect')
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.357,1.3,8.0,10.6,'rect')
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.500,1.3,8.0,10.6,'rect')
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.643,1.3,8.0,10.6,'rect')
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.786,1.3,8.0,10.6,'rect')
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.929,1.3,8.0,10.6,'rect')
    s.win(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.5,1.7,0.12,3.4,'door')
def finish(s):
    s.band(X(0.06),X(0.94),Y(0.04),Y(0.96),0,0.9,mat='trim',off=0.06)
    s.band(X(0.06),X(0.94),Y(0.04),Y(0.96),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.band(X(0.06),X(0.94),Y(0.04),Y(0.96),11.2,12.1,mat='trim',off=0.12); s.steps(((X(0.06),Y(0.96)),(X(0.06),Y(0.04))),0.5,w=3.4,top=0.9,n=4)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-l largest discrepancy): creamy limestone belt courses and stacked coved cornice on the W front, 3-bay pilasters, and two arched entrances with steps.
    # limestone belt courses + coved cornice (W front), 3-bay pilasters, two entrances
    for h in (4.0,8.0): s.seg((X(0.052),Y(0.04)),(X(0.052),Y(0.96)),h,h+0.45,'trim')
    s.box(X(0.025),X(0.075),Y(0.02),Y(0.98),11.15,11.75,mat='trim'); s.box(X(0.04),X(0.07),Y(0.02),Y(0.98),11.75,12.45,mat='trim')
    for f in (0.04,0.35,0.65,0.96): s.box(X(0.04),X(0.07),Y(f)-0.3,Y(f)+0.3,0,11.15,mat='trim')
    for t in (0.22,0.78):
        s.win(((X(0.05),Y(0.96)),(X(0.05),Y(0.04))),t,1.9,0.1,3.6,'arch')
        s.steps(((X(0.05),Y(0.96)),(X(0.05),Y(0.04))),t,w=3.0,top=0.9,n=4)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 12.0m, total 13.2m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
