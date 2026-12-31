#!/usr/bin/env python3
"""Wright Block (82001342), 408-412 DeMers Ave., Grand Forks.
Evidence read/viewed 2026-12-30: Wright Block commercial brick flat roof front 3 bays; photo shows rear/side plain walls small upper windows over concrete block lower wall.
Match: score 90.0 dist 0.0m area 545m2 evidence ['point-in-footprint', 'dist 0.0m']. Identity accepted pending judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (-40.55 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='82001342'; NAME='Wright Block'; GERS='d7bcad09-5a24-4ab3-9dfa-9397c6bec47f'
ANG=-40.55; EAVE=9.0; TOTAL=9.6
WALL=[0.62, 0.42, 0.3, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.24, 0.34, 0.40, 1]; TEXTURE='brick'
ANCHOR=(-97.03215884, 47.92431868)
FOOTPRINTS=[{'gersId': 'd7bcad09-5a24-4ab3-9dfa-9397c6bec47f', 'version': 1, 'outline': [[-97.0319711, 47.9242999], [-97.0319857, 47.924308], [-97.0322755, 47.9244685], [-97.0324342, 47.924347], [-97.0321277, 47.92417], [-97.0319711, 47.9242999]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000006000000b33a83d00b4258c0191989754ff6474024dcbf0d0c4258c031b77bb94ff64740923d42cd104258c052d7dafb54f647406711e566134258c0ee93a30051f64740ed3257610e4258c0dff8da334bf64740b33a83d00b4258c0191989754ff64740',-97.03215884,47.92431868)
T,_th=uv_transform(ANG)
UV=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.04),X(0.96),Y(0.04),Y(0.96),0,EAVE)
    s.box(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE,EAVE+0.45,mat='roof')
def identity(s):
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.100,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.300,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.700,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.900,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.100,1.1,3.50,5.40,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.300,1.1,3.50,5.40,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.500,1.1,3.50,5.40,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.700,1.1,3.50,5.40,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.900,1.1,3.50,5.40,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.100,1.1,6.10,8.00,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.300,1.1,6.10,8.00,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.500,1.1,6.10,8.00,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.700,1.1,6.10,8.00,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.900,1.1,6.10,8.00,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.100,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.300,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.700,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.900,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.100,1.1,3.50,5.40,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.300,1.1,3.50,5.40,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.500,1.1,3.50,5.40,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.700,1.1,3.50,5.40,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.900,1.1,3.50,5.40,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.100,1.1,6.10,8.00,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.300,1.1,6.10,8.00,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.500,1.1,6.10,8.00,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.700,1.1,6.10,8.00,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.900,1.1,6.10,8.00,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.071,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.214,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.357,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.643,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.786,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.929,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.071,1.1,3.50,5.40,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.214,1.1,3.50,5.40,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.357,1.1,3.50,5.40,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.500,1.1,3.50,5.40,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.643,1.1,3.50,5.40,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.786,1.1,3.50,5.40,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.929,1.1,3.50,5.40,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.071,1.1,6.10,8.00,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.214,1.1,6.10,8.00,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.357,1.1,6.10,8.00,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.500,1.1,6.10,8.00,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.643,1.1,6.10,8.00,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.786,1.1,6.10,8.00,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.929,1.1,6.10,8.00,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.071,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.214,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.357,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.643,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.786,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.929,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.071,1.1,3.50,5.40,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.214,1.1,3.50,5.40,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.357,1.1,3.50,5.40,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.500,1.1,3.50,5.40,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.643,1.1,3.50,5.40,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.786,1.1,3.50,5.40,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.929,1.1,3.50,5.40,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.071,1.1,6.10,8.00,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.214,1.1,6.10,8.00,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.357,1.1,6.10,8.00,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.500,1.1,6.10,8.00,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.643,1.1,6.10,8.00,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.786,1.1,6.10,8.00,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.929,1.1,6.10,8.00,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.0,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.85,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.brackets(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),EAVE-0.1,n=10)
    s.box(X(0.18),X(0.82),Y(0.04)-0.18,Y(0.04)+0.05,3.35,4.05,mat='accent')
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): invented regular grid blanked on the plain side/rear walls, replaced by a scored concrete-block lower wall with one row of small upper windows, 3-bay front end kept legible, and cornice (accent now glass).

    # plain rear/side: blank invented grid, concrete-block lower wall, small upper windows; 3-bay front end
    s.seg((X(0.96),Y(0.04)-0.14),(X(0.04),Y(0.04)-0.14),0.6,EAVE,'wall')
    s.seg((X(0.04),Y(0.96)+0.14),(X(0.96),Y(0.96)+0.14),0.6,EAVE,'wall')
    s.seg((X(0.96),Y(0.04)-0.20),(X(0.04),Y(0.04)-0.20),0,4.6,'trim')
    for h in (1.15,2.3,3.45): s.seg((X(0.96),Y(0.04)-0.26),(X(0.04),Y(0.04)-0.26),h,h+0.12,'accent')
    for i in range(6):
        t=(i+0.5)/6
        s.win(((X(0.04),Y(0.04)-0.24),(X(0.96),Y(0.04)-0.24)),t,1.35,5.6,7.7,'rect')
    for t in (0.25,0.5,0.75):
        for h in (0.6,3.9,6.6): s.win(((X(0.96)+0.20,Y(0.04)),(X(0.96)+0.20,Y(0.96))),t,1.6,h,h+2.1,'rect')
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.25,EAVE+0.5,mat='trim',off=0.28)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.0m total 9.6m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
