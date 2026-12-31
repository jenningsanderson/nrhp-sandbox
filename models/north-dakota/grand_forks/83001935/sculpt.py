#!/usr/bin/env python3
"""Finks and Gokey Block (83001935), 414-420 DeMers Ave., Grand Forks.
Evidence read/viewed 2026-12-30: 2-story 19th-c commercial Finks and Gokey Block brick stone trim flat roof front 9 bays, corner entrance, storefronts; photo viewed.
Match: score 39.3 dist 0.7m area 360m2 evidence ['dist 0.7m']. Identity accepted pending judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (138.84 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='83001935'; NAME='Finks and Gokey Block'; GERS='210d67c6-a340-4aeb-86e8-4efa43580014'
ANG=138.84; EAVE=8.0; TOTAL=8.6
WALL=[0.62, 0.42, 0.3, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.24, 0.34, 0.40, 1]; TEXTURE='brick'
ANCHOR=(-97.0323781, 47.92415698)
FOOTPRINTS=[{'gersId': '210d67c6-a340-4aeb-86e8-4efa43580014', 'version': 1, 'outline': [[-97.0324558, 47.9242837], [-97.0325682, 47.9241886], [-97.0323052, 47.9240327], [-97.0321832, 47.9241229], [-97.0324558, 47.9242837]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000031e47dc1134258c0e9dca3ed4ef64740ef78ee98154258c0032be2cf4bf64740685fd449114258c0a07719b446f64740c3de1f4a0f4258c00a7ec0a849f6474031e47dc1134258c0e9dca3ed4ef64740',-97.0323781,47.92415698)
T,_th=uv_transform(ANG)
UV=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.03),X(0.97),Y(0.03),Y(0.97),0,EAVE)
    s.box(X(0.03),X(0.97),Y(0.03),Y(0.97),EAVE,EAVE+0.45,mat='roof')
def identity(s):
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.056,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.167,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.278,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.389,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.611,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.722,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.833,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.944,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.056,1.1,4.30,6.20,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.167,1.1,4.30,6.20,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.278,1.1,4.30,6.20,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.389,1.1,4.30,6.20,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.500,1.1,4.30,6.20,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.611,1.1,4.30,6.20,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.722,1.1,4.30,6.20,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.833,1.1,4.30,6.20,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.944,1.1,4.30,6.20,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.056,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.167,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.278,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.389,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.611,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.722,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.833,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.944,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.056,1.1,4.30,6.20,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.167,1.1,4.30,6.20,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.278,1.1,4.30,6.20,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.389,1.1,4.30,6.20,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.500,1.1,4.30,6.20,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.611,1.1,4.30,6.20,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.722,1.1,4.30,6.20,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.833,1.1,4.30,6.20,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.944,1.1,4.30,6.20,'rect')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.100,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.300,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.700,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.900,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.100,1.1,4.30,6.20,'rect')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.300,1.1,4.30,6.20,'rect')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.500,1.1,4.30,6.20,'rect')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.700,1.1,4.30,6.20,'rect')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.900,1.1,4.30,6.20,'rect')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.100,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.300,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.700,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.900,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.100,1.1,4.30,6.20,'rect')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.300,1.1,4.30,6.20,'rect')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.500,1.1,4.30,6.20,'rect')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.700,1.1,4.30,6.20,'rect')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.900,1.1,4.30,6.20,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.5,1.7,0.12,3.0,'door')
def finish(s):
    s.band(X(0.03),X(0.97),Y(0.03),Y(0.97),0,0.85,mat='trim',off=0.06)
    s.band(X(0.03),X(0.97),Y(0.03),Y(0.97),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.brackets(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),EAVE-0.1,n=18)
    s.box(X(0.18),X(0.82),Y(0.03)-0.18,Y(0.03)+0.05,3.35,4.05,mat='accent')
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): nine-bay front with piers, regular upper sash over glazed storefronts and sign band, corner entrance with canopy on the end wall, and corbelled cornice (accent now glass).

    # 9-bay front, storefronts, corner entrance, sign band, cornice
    for i in range(9):
        t=(i+0.5)/9
        s.win(((X(0.03),Y(0.03)-0.20),(X(0.97),Y(0.03)-0.20)),t,1.45,4.6,6.9,'rect')
        if i<8: s.win(((X(0.03),Y(0.03)-0.20),(X(0.97),Y(0.03)-0.20)),t,1.9,0.4,3.2,'rect')
    for i in range(10): s.box(X(0.03+0.094*i)-0.24,X(0.03+0.094*i)+0.24,Y(0.03)-0.30,Y(0.03),0,EAVE,mat='trim')
    s.seg((X(0.03),Y(0.03)-0.26),(X(0.97),Y(0.03)-0.26),3.45,4.25,'accent')
    s.win(((X(0.97)+0.20,Y(0.03)),(X(0.97)+0.20,Y(0.97))),0.16,2.2,0.12,3.3,'door')
    s.box(X(0.90),X(0.99),Y(0.03)-0.55,Y(0.10),3.35,3.65,mat='trim')
    for t in (0.35,0.6,0.85): s.win(((X(0.97)+0.20,Y(0.03)),(X(0.97)+0.20,Y(0.97))),t,1.45,4.6,6.9,'rect')
    s.band(X(0.03),X(0.97),Y(0.03),Y(0.97),EAVE-0.3,EAVE+0.6,mat='trim',off=0.30)
    s.brackets(((X(0.03),Y(0.03)-0.28),(X(0.97),Y(0.03)-0.28)),EAVE-0.45,n=18)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.0m total 8.6m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
