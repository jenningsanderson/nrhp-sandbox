#!/usr/bin/env python3
"""Telephone Co. Building (82001340), 24 N. 4th St., Grand Forks.
Evidence read/viewed 2026-12-30: 2-story Telephone Co Building commercial vernacular classical detail, brick painted light, flat roof, tall narrow windows 6 bays side, cornice; photo viewed.
Match: score 90.0 dist 0.0m area 299m2 evidence ['point-in-footprint', 'dist 0.0m']. Identity accepted pending judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (50.18 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='82001340'; NAME='Telephone Co. Building'; GERS='958654f2-f62e-4bf2-a2d2-846e3cd5e6bf'
ANG=50.18; EAVE=8.0; TOTAL=8.6
WALL=[0.88, 0.86, 0.8, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.24, 0.34, 0.40, 1]; TEXTURE='brick'
ANCHOR=(-97.03234725, 47.92520208)
FOOTPRINTS=[{'gersId': '958654f2-f62e-4bf2-a2d2-846e3cd5e6bf', 'version': 2, 'outline': [[-97.032311, 47.9253201], [-97.0325136, 47.9251562], [-97.0323835, 47.925084], [-97.0321809, 47.925248], [-97.032311, 47.9253201]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000045132862114258c06dea97e370f64740372becb3144258c08858b3846bf64740855b3e92124258c0c4060b2769f6474093437a400f4258c03f58c6866ef6474045132862114258c06dea97e370f64740',-97.03234725,47.92520208)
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
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.125,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.375,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.875,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.125,1.1,4.30,6.20,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.375,1.1,4.30,6.20,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.625,1.1,4.30,6.20,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.875,1.1,4.30,6.20,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.125,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.375,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.625,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.875,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.125,1.1,4.30,6.20,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.375,1.1,4.30,6.20,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.625,1.1,4.30,6.20,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.875,1.1,4.30,6.20,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.083,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.250,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.417,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.583,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.750,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.917,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.083,1.1,4.30,6.20,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.250,1.1,4.30,6.20,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.417,1.1,4.30,6.20,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.583,1.1,4.30,6.20,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.750,1.1,4.30,6.20,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.917,1.1,4.30,6.20,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.083,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.250,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.417,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.583,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.750,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.917,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.083,1.1,4.30,6.20,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.250,1.1,4.30,6.20,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.417,1.1,4.30,6.20,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.583,1.1,4.30,6.20,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.750,1.1,4.30,6.20,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.917,1.1,4.30,6.20,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.0,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.85,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.brackets(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),EAVE-0.1,n=8)
    s.box(X(0.18),X(0.82),Y(0.04)-0.18,Y(0.04)+0.05,3.35,4.05,mat='accent')
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): six bays of tall narrow rectangular windows on both floors between piers, central entrance, and a strong projecting cornice with brackets (accent now glass).

    # tall narrow 6-bay windows, strong cornice
    for i in range(6):
        t=(i+0.5)/6
        for h in (0.7,4.3): s.win(((X(0.04),Y(0.04)-0.20),(X(0.96),Y(0.04)-0.20)),t,1.25,h,h+2.9,'rect')
    for i in range(7): s.box(X(0.04+0.153*i)-0.22,X(0.04+0.153*i)+0.22,Y(0.04)-0.28,Y(0.04),0,EAVE,mat='trim')
    s.win(((X(0.04),Y(0.04)-0.24),(X(0.96),Y(0.04)-0.24)),0.5,1.8,0.12,3.2,'door')
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.3,EAVE+0.7,mat='trim',off=0.34)
    s.brackets(((X(0.04),Y(0.04)-0.32),(X(0.96),Y(0.04)-0.32)),EAVE-0.45,n=14)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.0m total 8.6m from Section 7/photo proportions; Overture height 8.527303695678711.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
