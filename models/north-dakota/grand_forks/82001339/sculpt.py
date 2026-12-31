#!/usr/bin/env python3
"""Stratford Building (82001339), 311 DeMers Ave., Grand Forks.
Evidence read/viewed 2026-12-30: 3-story Stratford Building vernacular/Craftsman commercial, brick and tile brick, flat roof, front 3 bays, rusticated stone ground floor arched entries; photo viewed.
Match: score 90.0 dist 0.0m area 602m2 evidence ['point-in-footprint', 'dist 0.0m']. Identity accepted pending judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (-39.66 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='82001339'; NAME='Stratford Building'; GERS='ea84da09-1d8e-4c51-bf9f-a89c3029cc79'
ANG=-39.66; EAVE=11.0; TOTAL=11.7
WALL=[0.38, 0.2, 0.15, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.24, 0.34, 0.40, 1]; TEXTURE='brick'
ANCHOR=(-97.030885, 47.92462032)
FOOTPRINTS=[{'gersId': 'ea84da09-1d8e-4c51-bf9f-a89c3029cc79', 'version': 1, 'outline': [[-97.0311251, 47.9246365], [-97.0308184, 47.9244649], [-97.0306449, 47.9246042], [-97.0309516, 47.9247757], [-97.0311251, 47.9246365]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000006ca521f4fd4158c00d18247d5af647405d07bdedf84158c063e6a7dd54f6474082d20616f64158c0435f306e59f6474091706b1cfb4158c058d1d50c5ff647406ca521f4fd4158c00d18247d5af64740',-97.030885,47.92462032)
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
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.167,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.833,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.167,1.1,4.17,6.07,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.500,1.1,4.17,6.07,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.833,1.1,4.17,6.07,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.167,1.1,7.43,9.33,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.500,1.1,7.43,9.33,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.833,1.1,7.43,9.33,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.167,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.500,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.833,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.167,1.1,4.17,6.07,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.500,1.1,4.17,6.07,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.833,1.1,4.17,6.07,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.167,1.1,7.43,9.33,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.500,1.1,7.43,9.33,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.833,1.1,7.43,9.33,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.062,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.188,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.312,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.438,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.562,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.688,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.812,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.938,1.1,0.90,2.80,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.062,1.1,4.17,6.07,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.188,1.1,4.17,6.07,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.312,1.1,4.17,6.07,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.438,1.1,4.17,6.07,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.562,1.1,4.17,6.07,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.688,1.1,4.17,6.07,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.812,1.1,4.17,6.07,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.938,1.1,4.17,6.07,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.062,1.1,7.43,9.33,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.188,1.1,7.43,9.33,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.312,1.1,7.43,9.33,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.438,1.1,7.43,9.33,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.562,1.1,7.43,9.33,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.688,1.1,7.43,9.33,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.812,1.1,7.43,9.33,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.938,1.1,7.43,9.33,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.062,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.188,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.312,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.438,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.562,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.688,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.812,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.938,1.1,0.90,2.80,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.062,1.1,4.17,6.07,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.188,1.1,4.17,6.07,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.312,1.1,4.17,6.07,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.438,1.1,4.17,6.07,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.562,1.1,4.17,6.07,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.688,1.1,4.17,6.07,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.812,1.1,4.17,6.07,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.938,1.1,4.17,6.07,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.062,1.1,7.43,9.33,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.188,1.1,7.43,9.33,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.312,1.1,7.43,9.33,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.438,1.1,7.43,9.33,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.562,1.1,7.43,9.33,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.688,1.1,7.43,9.33,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.812,1.1,7.43,9.33,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.938,1.1,7.43,9.33,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.0,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.85,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.brackets(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),EAVE-0.1,n=6)
    s.box(X(0.18),X(0.82),Y(0.04)-0.18,Y(0.04)+0.05,3.35,4.05,mat='accent')
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): rusticated stone ground floor with scored joints and three arched entries under awnings, regular rectangular sash above on the side and 3-bay end, and projecting cornice (accent now glass).

    # rusticated stone ground floor, arched entries, 3-bay end + regular side sash
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,3.6,mat='trim',off=0.20)
    for h in (0.9,1.8,2.7): s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),h,h+0.14,mat='accent',off=0.24)
    for t in (0.22,0.5,0.78):
        s.win(((X(0.04),Y(0.04)-0.26),(X(0.96),Y(0.04)-0.26)),t,2.0,0.15,3.25,'arch')
        s.box(X(0.04+0.92*(t-0.07)),X(0.04+0.92*(t+0.07)),Y(0.04)-1.5,Y(0.04)-0.1,3.3,3.55,mat='roof')
    for i in range(7):
        t=(i+0.5)/7
        for h in (4.5,7.8): s.win(((X(0.04),Y(0.04)-0.20),(X(0.96),Y(0.04)-0.20)),t,1.5,h,h+2.2,'rect')
    for t in (0.25,0.5,0.75):
        for h in (4.5,7.8): s.win(((X(0.97)+0.20,Y(0.04)),(X(0.97)+0.20,Y(0.96))),t,1.5,h,h+2.2,'rect')
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.3,EAVE+0.55,mat='trim',off=0.30)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.0m total 11.7m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
