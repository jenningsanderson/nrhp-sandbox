#!/usr/bin/env python3
"""Edgar Building (83001934), 314 Kittson Ave., Grand Forks.
Evidence read/viewed 2026-12-30: 2-story Art Deco Edgar Building brick flat roof, zigzag stone ornament, central large upper window, storefront sign band; photo viewed.
Match: score 37.6 dist 2.4m area 228m2 evidence ['dist 2.4m']. Identity accepted pending judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (140.01 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='83001934'; NAME='Edgar Building'; GERS='d6028010-2e9e-446d-8b5c-48cb65ffa8ab'
ANG=140.01; EAVE=7.5; TOTAL=8.2
WALL=[0.38, 0.2, 0.15, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.24, 0.34, 0.40, 1]; TEXTURE='brick'
ANCHOR=(-97.02987988, 47.92412468)
FOOTPRINTS=[{'gersId': 'd6028010-2e9e-446d-8b5c-48cb65ffa8ab', 'version': 2, 'outline': [[-97.0300656, 47.9241848], [-97.0297602, 47.9240121], [-97.0296942, 47.9240645], [-97.0299995, 47.9242373], [-97.0300656, 47.9241848]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000042f4498ec4158c0ebba01b04bf647403c6e5397e74158c0dc4d4b0746f6474060788082e64158c08272dbbe47f647405ed90583eb4158c0269f68684df64740042f4498ec4158c0ebba01b04bf64740',-97.02987988,47.92412468)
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
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.167,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.833,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.167,1.1,4.05,5.95,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.500,1.1,4.05,5.95,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.833,1.1,4.05,5.95,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.167,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.833,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.167,1.1,4.05,5.95,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.500,1.1,4.05,5.95,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.833,1.1,4.05,5.95,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.100,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.300,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.700,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.900,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.100,1.1,4.05,5.95,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.300,1.1,4.05,5.95,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.500,1.1,4.05,5.95,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.700,1.1,4.05,5.95,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.900,1.1,4.05,5.95,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.100,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.300,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.700,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.900,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.100,1.1,4.05,5.95,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.300,1.1,4.05,5.95,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.500,1.1,4.05,5.95,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.700,1.1,4.05,5.95,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.900,1.1,4.05,5.95,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.0,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.85,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.brackets(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),EAVE-0.1,n=6)
    s.box(X(0.18),X(0.82),Y(0.04)-0.18,Y(0.04)+0.05,3.35,4.05,mat='accent')
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): Art Deco identity moved to the narrow front end: central large upper window, storefront with sign band, stepped zigzag stone ornament, corner piers and stepped central parapet (accent now glass).

    # Art Deco narrow front on W end: central large upper window, storefront/sign, zigzag ornament, stepped parapet
    for f in (0.04,0.96): s.box(X(0.04)-0.34,X(0.04),Y(f)-0.30,Y(f)+0.30,0,EAVE+0.9,mat='trim')
    s.win(((X(0.04)-0.20,Y(0.04)),(X(0.04)-0.20,Y(0.96))),0.5,3.4,4.4,6.9,'rect')
    for t in (0.24,0.76): s.win(((X(0.04)-0.20,Y(0.04)),(X(0.04)-0.20,Y(0.96))),t,1.5,0.4,2.9,'rect')
    s.win(((X(0.04)-0.24,Y(0.04)),(X(0.04)-0.24,Y(0.96))),0.5,1.7,0.12,2.9,'door')
    s.seg((X(0.04)-0.28,Y(0.08)),(X(0.04)-0.28,Y(0.92)),3.15,3.95,'trim')
    s.seg((X(0.04)-0.36,Y(0.22)),(X(0.04)-0.36,Y(0.78)),3.35,3.75,'accent')
    for i in range(7):
        yy=Y(0.12+0.127*i); s.box(X(0.04)-0.42,X(0.04)-0.10,yy-0.28,yy+0.28,EAVE-0.75+(0.35 if i%2 else 0),EAVE-0.25+(0.35 if i%2 else 0),mat='trim')
    s.box(X(0.04)-0.35,X(0.16),Y(0.34),Y(0.66),EAVE,EAVE+1.15,mat='wall')
    s.box(X(0.04)-0.45,X(0.18),Y(0.30),Y(0.70),EAVE+1.15,EAVE+1.45,mat='trim')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.5m total 8.2m from Section 7/photo proportions; Overture height 5.013812065124512.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
