#!/usr/bin/env python3
"""Odd Fellows Block (82001334), 23-25 S. 4th St., Grand Forks.
Evidence read/viewed 2026-12-30: 3-story Odd Fellows Block, commercial vernacular Romanesque detail, flat roof, brick, arched upper windows in 3 groups, later storefront awning; photo viewed.
Match: score 90.0 dist 0.0m area 380m2 evidence ['point-in-footprint', 'dist 0.0m']. Identity accepted pending judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (-39.99 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='82001334'; NAME='Odd Fellows Block'; GERS='16cf83a2-7502-47cf-b5f5-e8bb5cbb72cd'
ANG=-39.99; EAVE=11.0; TOTAL=11.6
WALL=[0.48, 0.26, 0.18, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.24, 0.34, 0.40, 1]; TEXTURE='brick'
ANCHOR=(-97.0301702, 47.9239034)
FOOTPRINTS=[{'gersId': '16cf83a2-7502-47cf-b5f5-e8bb5cbb72cd', 'version': 2, 'outline': [[-97.0303825, 47.9239518], [-97.0300634, 47.9237712], [-97.0299579, 47.9238551], [-97.030277, 47.9240355], [-97.0303825, 47.9239518]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000baf770c9f14158c0480a760d44f647409ff3098fec4158c04b7e7a223ef6474070308ad4ea4158c0145f48e240f647408b34f10ef04158c0e86b96cb46f64740baf770c9f14158c0480a760d44f64740',-97.0301702,47.9239034)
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
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.083,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.250,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.417,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.750,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.917,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.083,1.1,4.17,6.07,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.250,1.1,4.17,6.07,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.417,1.1,4.17,6.07,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.583,1.1,4.17,6.07,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.750,1.1,4.17,6.07,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.917,1.1,4.17,6.07,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.083,1.1,7.43,9.33,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.250,1.1,7.43,9.33,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.417,1.1,7.43,9.33,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.583,1.1,7.43,9.33,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.750,1.1,7.43,9.33,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.917,1.1,7.43,9.33,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.083,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.250,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.417,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.583,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.750,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.917,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.083,1.1,4.17,6.07,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.250,1.1,4.17,6.07,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.417,1.1,4.17,6.07,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.583,1.1,4.17,6.07,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.750,1.1,4.17,6.07,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.917,1.1,4.17,6.07,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.083,1.1,7.43,9.33,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.250,1.1,7.43,9.33,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.417,1.1,7.43,9.33,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.583,1.1,7.43,9.33,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.750,1.1,7.43,9.33,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.917,1.1,7.43,9.33,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.100,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.300,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.500,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.700,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.900,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.100,1.1,4.17,6.07,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.300,1.1,4.17,6.07,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.500,1.1,4.17,6.07,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.700,1.1,4.17,6.07,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.900,1.1,4.17,6.07,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.100,1.1,7.43,9.33,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.300,1.1,7.43,9.33,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.500,1.1,7.43,9.33,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.700,1.1,7.43,9.33,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.900,1.1,7.43,9.33,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.100,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.300,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.500,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.700,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.900,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.100,1.1,4.17,6.07,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.300,1.1,4.17,6.07,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.500,1.1,4.17,6.07,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.700,1.1,4.17,6.07,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.900,1.1,4.17,6.07,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.100,1.1,7.43,9.33,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.300,1.1,7.43,9.33,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.500,1.1,7.43,9.33,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.700,1.1,7.43,9.33,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.900,1.1,7.43,9.33,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.0,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.85,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.brackets(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),EAVE-0.1,n=12)
    s.box(X(0.18),X(0.82),Y(0.04)-0.18,Y(0.04)+0.05,3.35,4.05,mat='accent')
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): glazed storefront with central door under a full-width awning and sign band, three regular arched upper window groups between piers, and a projecting corbelled Romanesque cornice (accent now glass).

    # storefront + awning level, arched upper groups, Romanesque cornice
    for t in (0.20,0.50,0.80): s.win(((X(0.04),Y(0.04)-0.20),(X(0.96),Y(0.04)-0.20)),t,4.6,0.35,3.15,'rect')
    s.win(((X(0.04),Y(0.04)-0.22),(X(0.96),Y(0.04)-0.22)),0.50,1.8,0.12,3.1,'door')
    s.box(X(0.06),X(0.94),Y(0.04)-1.9,Y(0.04)-0.05,3.25,3.5,mat='trim')
    s.seg((X(0.04),Y(0.04)-0.24),(X(0.96),Y(0.04)-0.24),3.6,4.25,'accent')
    for g in (0.20,0.50,0.80):
        for dt in (-0.075,0,0.075):
            for h in (4.7,7.9): s.win(((X(0.04),Y(0.04)-0.20),(X(0.96),Y(0.04)-0.20)),g+dt,1.15,h,h+2.3,'arch')
    for i in range(4): s.box(X(0.04+0.307*i)-0.26,X(0.04+0.307*i)+0.26,Y(0.04)-0.30,Y(0.04),3.6,EAVE,mat='trim')
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.3,EAVE+0.6,mat='trim',off=0.30)
    s.brackets(((X(0.04),Y(0.04)-0.28),(X(0.96),Y(0.04)-0.28)),EAVE-0.4,n=16)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.0m total 11.6m from Section 7/photo proportions; Overture height 11.555586814880371.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
