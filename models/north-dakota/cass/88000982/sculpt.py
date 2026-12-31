#!/usr/bin/env python3
"""Barrington Apartments (88000982), 219 Twelfth St., S, Fargo.
Evidence read/viewed 2026-12-30: Barrington Apartments: 3-story + raised basement, 116x41ft, coarse red brick Elizabethan Revival, four tower forms on east facade, soldier-course cornices/window heads, parapet, 6/6-4/4-3/1 and 12/12 windows; photo viewed.
Match: certain: named footprint, score 58.2, dist 6.8m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-l); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='88000982'; NAME='Barrington Apartments'; GERS='ca9d95eb-8b47-4043-835a-a3e4014d595c'
ANG=0; EAVE=10.0; TOTAL=11.6
WALL=[0.56, 0.32, 0.26, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.8, 0.72, 0.62, 1]; TEXTURE='brick'
ANCHOR=(-96.797840425,46.87213945833333)
FOOTPRINTS=[{"gersId": 'ca9d95eb-8b47-4043-835a-a3e4014d595c', "version": 2, "outline": [[-96.7977817, 46.8722082], [-96.7977841, 46.8721898], [-96.7978765, 46.8721953], [-96.7978828, 46.8721463], [-96.7978587, 46.8721448], [-96.7978735, 46.8720289], [-96.7978955, 46.8720303], [-96.7979033, 46.8719693], [-96.7977533, 46.8719603], [-96.7977112, 46.8722879], [-96.7978769, 46.8722978], [-96.7978876, 46.8722146], [-96.7977817, 46.8722082]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d0000003ab6f9da0e3358c0ca26af84a46f474034b10ae50e3358c0d07355eaa36f4740ce6f9868103358c0ca9c7818a46f47409e020583103358c0e8e96d7da26f474010d5ef1d103358c030b0d870a26f47401536035c103358c05b559ba49e6f4740098849b8103358c07fcf59b09e6f4740b6b700d9103358c0da4ea5b09c6f4740ab71db630e3358c086f425659c6f4740c9e946b30d3358c028994121a76f4740f8ee456a103358c0b6af4d74a76f474092f82697103358c0ff0b5fbaa46f47403ab6f9da0e3358c0ca26af84a46f4740',-96.797840425,46.87213945833333)
T,_th=uv_transform(ANG)
UV=PTS
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.06),X(0.9),Y(0.03),Y(0.97),0,EAVE)
    s.box(X(0.06),X(0.9),Y(0.03),Y(0.97),EAVE,EAVE+0.45,mat='roof')
    s.walls(X(0.86),X(1.0),Y(0.08),Y(0.24),0,10.8); s.walls(X(0.86),X(1.0),Y(0.36),Y(0.52),0,10.8); s.walls(X(0.86),X(1.0),Y(0.62),Y(0.78),0,10.8); s.walls(X(0.86),X(1.0),Y(0.84),Y(0.98),0,10.8)
def identity(s):
    s.win(((X(0.06),Y(0.03)),(X(0.9),Y(0.03))),0.167,1.0,0.7,2.2,'rect')
    s.win(((X(0.06),Y(0.03)),(X(0.9),Y(0.03))),0.500,1.0,0.7,2.2,'rect')
    s.win(((X(0.06),Y(0.03)),(X(0.9),Y(0.03))),0.833,1.0,0.7,2.2,'rect')
    s.win(((X(0.06),Y(0.03)),(X(0.9),Y(0.03))),0.167,1.1,3.0,5.2,'rect')
    s.win(((X(0.06),Y(0.03)),(X(0.9),Y(0.03))),0.500,1.1,3.0,5.2,'rect')
    s.win(((X(0.06),Y(0.03)),(X(0.9),Y(0.03))),0.833,1.1,3.0,5.2,'rect')
    s.win(((X(0.06),Y(0.03)),(X(0.9),Y(0.03))),0.167,1.1,6.0,8.2,'rect')
    s.win(((X(0.06),Y(0.03)),(X(0.9),Y(0.03))),0.500,1.1,6.0,8.2,'rect')
    s.win(((X(0.06),Y(0.03)),(X(0.9),Y(0.03))),0.833,1.1,6.0,8.2,'rect')
    s.win(((X(0.06),Y(0.03)),(X(0.9),Y(0.03))),0.167,0.9,8.6,9.7,'rect')
    s.win(((X(0.06),Y(0.03)),(X(0.9),Y(0.03))),0.500,0.9,8.6,9.7,'rect')
    s.win(((X(0.06),Y(0.03)),(X(0.9),Y(0.03))),0.833,0.9,8.6,9.7,'rect')
    s.win(((X(0.9),Y(0.97)),(X(0.06),Y(0.97))),0.167,1.0,0.7,2.2,'rect')
    s.win(((X(0.9),Y(0.97)),(X(0.06),Y(0.97))),0.500,1.0,0.7,2.2,'rect')
    s.win(((X(0.9),Y(0.97)),(X(0.06),Y(0.97))),0.833,1.0,0.7,2.2,'rect')
    s.win(((X(0.9),Y(0.97)),(X(0.06),Y(0.97))),0.167,1.1,3.0,5.2,'rect')
    s.win(((X(0.9),Y(0.97)),(X(0.06),Y(0.97))),0.500,1.1,3.0,5.2,'rect')
    s.win(((X(0.9),Y(0.97)),(X(0.06),Y(0.97))),0.833,1.1,3.0,5.2,'rect')
    s.win(((X(0.9),Y(0.97)),(X(0.06),Y(0.97))),0.167,1.1,6.0,8.2,'rect')
    s.win(((X(0.9),Y(0.97)),(X(0.06),Y(0.97))),0.500,1.1,6.0,8.2,'rect')
    s.win(((X(0.9),Y(0.97)),(X(0.06),Y(0.97))),0.833,1.1,6.0,8.2,'rect')
    s.win(((X(0.9),Y(0.97)),(X(0.06),Y(0.97))),0.167,0.9,8.6,9.7,'rect')
    s.win(((X(0.9),Y(0.97)),(X(0.06),Y(0.97))),0.500,0.9,8.6,9.7,'rect')
    s.win(((X(0.9),Y(0.97)),(X(0.06),Y(0.97))),0.833,0.9,8.6,9.7,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.056,1.0,0.7,2.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.167,1.0,0.7,2.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.278,1.0,0.7,2.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.389,1.0,0.7,2.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.611,1.0,0.7,2.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.722,1.0,0.7,2.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.833,1.0,0.7,2.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.944,1.0,0.7,2.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.056,1.1,3.0,5.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.167,1.1,3.0,5.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.278,1.1,3.0,5.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.389,1.1,3.0,5.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.500,1.1,3.0,5.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.611,1.1,3.0,5.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.722,1.1,3.0,5.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.833,1.1,3.0,5.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.944,1.1,3.0,5.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.056,1.1,6.0,8.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.167,1.1,6.0,8.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.278,1.1,6.0,8.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.389,1.1,6.0,8.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.500,1.1,6.0,8.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.611,1.1,6.0,8.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.722,1.1,6.0,8.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.833,1.1,6.0,8.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.944,1.1,6.0,8.2,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.056,0.9,8.6,9.7,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.167,0.9,8.6,9.7,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.278,0.9,8.6,9.7,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.389,0.9,8.6,9.7,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.500,0.9,8.6,9.7,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.611,0.9,8.6,9.7,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.722,0.9,8.6,9.7,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.833,0.9,8.6,9.7,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.944,0.9,8.6,9.7,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.056,1.0,0.7,2.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.167,1.0,0.7,2.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.278,1.0,0.7,2.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.389,1.0,0.7,2.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.500,1.0,0.7,2.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.611,1.0,0.7,2.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.722,1.0,0.7,2.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.833,1.0,0.7,2.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.944,1.0,0.7,2.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.056,1.1,3.0,5.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.167,1.1,3.0,5.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.278,1.1,3.0,5.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.389,1.1,3.0,5.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.500,1.1,3.0,5.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.611,1.1,3.0,5.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.722,1.1,3.0,5.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.833,1.1,3.0,5.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.944,1.1,3.0,5.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.056,1.1,6.0,8.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.167,1.1,6.0,8.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.278,1.1,6.0,8.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.389,1.1,6.0,8.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.500,1.1,6.0,8.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.611,1.1,6.0,8.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.722,1.1,6.0,8.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.833,1.1,6.0,8.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.944,1.1,6.0,8.2,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.056,0.9,8.6,9.7,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.167,0.9,8.6,9.7,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.278,0.9,8.6,9.7,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.389,0.9,8.6,9.7,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.500,0.9,8.6,9.7,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.611,0.9,8.6,9.7,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.722,0.9,8.6,9.7,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.833,0.9,8.6,9.7,'rect')
    s.win(((X(0.06),Y(0.97)),(X(0.06),Y(0.03))),0.944,0.9,8.6,9.7,'rect')
    s.win(((X(0.9),Y(0.03)),(X(0.9),Y(0.97))),0.5,1.7,0.12,2.6,'door')
def finish(s):
    s.band(X(0.06),X(0.9),Y(0.03),Y(0.97),0,0.9,mat='trim',off=0.06)
    s.band(X(0.06),X(0.9),Y(0.03),Y(0.97),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.band(X(0.06),X(0.94),Y(0.03),Y(0.97),9.4,10.15,mat='accent',off=0.10)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-l largest discrepancy): capped east tower forms with tower windows, soldier-course bands on both long elevations, and a regular 10-bay W window grid.
    # east tower caps + tower windows, soldier-course bands, regular W elevation windows
    for a,b in ((0.08,0.24),(0.36,0.52),(0.62,0.78),(0.84,0.98)):
        s.box(X(0.85),X(1.01),Y(a)-0.12,Y(b)+0.12,10.55,10.95,mat='accent')
        s.pyramid(X(0.93),Y((a+b)/2),WD*0.09,DP*(b-a)/2,10.95,TOTAL,mat='roof')
        for h in (1.6,4.6,7.6): s.win(((X(1.005),Y(a)),(X(1.005),Y(b))),0.5,1.1,h,h+2.2,'rect')
    for h in (3.3,6.3,9.3):
        s.seg((X(0.915),Y(0.03)),(X(0.915),Y(0.97)),h,h+0.4,'accent'); s.seg((X(0.045),Y(0.97)),(X(0.045),Y(0.03)),h,h+0.4,'accent')
    for i in range(10):
        for h in (1.5,4.5,7.5): s.win(((X(0.05),Y(0.97)),(X(0.05),Y(0.03))),(i+0.5)/10,1.0,h,h+2.1,'rect')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.0m, total 11.6m from Section 7/photo proportions; Overture height 7.889435768127441.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
