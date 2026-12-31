#!/usr/bin/env python3
"""Kegs Drive-In, The (11000603), 901 N. 5th St., Grand Forks.
Evidence read/viewed 2026-12-30: The Kegs Drive-In (1935): two barrel-shaped 2-story wood structures with vertical cedar slats, round steel corn-crib roofs with cupolas, connected by rectangular 2-story wood-frame carhop/counter building, vinyl front/stucco back; Section 7 read, Photos placeholder.
Match: assumptive: 134.2m2 footprint at 19.0m on corner lot; no rival of barrel-building scale. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (49.21 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='11000603'; NAME='Kegs Drive-In, The'; GERS='d43acb48-24ff-44f0-a8a8-ca52e57e664e'
ANG=49.21; EAVE=4.0; TOTAL=6.6
WALL=[0.55, 0.42, 0.3, 1]; ROOF=[0.45, 0.45, 0.48, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE='wood'
ANCHOR=(-97.0444494000,47.9301533750)
FOOTPRINTS=[{"gersId": 'd43acb48-24ff-44f0-a8a8-ca52e57e664e', "version": 5, "outline": [[-97.0444842, 47.9300719], [-97.0443349, 47.9301893], [-97.0444146, 47.9302348], [-97.0445639, 47.9301175], [-97.0444842, 47.9300719]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000140c42d4d84258c0dcb694980cf7474092640c62d64258c0694b677110f74740c19d55b0d74258c0f1cc15ef11f7474043458b22da4258c0f9f719170ef74740140c42d4d84258c0dcb694980cf74740',-97.0444494000,47.9301533750)
T,_th=uv_transform(ANG)
UV=[[x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)] for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.05),X(0.95),Y(0.32),Y(0.68),0,EAVE)
    s.prism([(X(0.05),Y(0.32)),(X(0.95),Y(0.32)),(X(0.95),Y(0.68)),(X(0.05),Y(0.68))],EAVE,EAVE+0.35,mat='roof',cap='roof')
def identity(s):
    s.win(((X(0.05),Y(0.32)),(X(0.95),Y(0.32))),0.167,1.1,0.90,1.77,'rect')
    s.win(((X(0.05),Y(0.32)),(X(0.95),Y(0.32))),0.833,1.1,0.90,1.77,'rect')
    s.win(((X(0.95),Y(0.68)),(X(0.05),Y(0.68))),0.167,1.1,0.90,1.77,'rect')
    s.win(((X(0.95),Y(0.68)),(X(0.05),Y(0.68))),0.5,1.1,0.90,1.77,'rect')
    s.win(((X(0.95),Y(0.68)),(X(0.05),Y(0.68))),0.833,1.1,0.90,1.77,'rect')
    s.win(((X(0.95),Y(0.32)),(X(0.95),Y(0.68))),0.25,1.1,0.90,1.77,'rect')
    s.win(((X(0.95),Y(0.32)),(X(0.95),Y(0.68))),0.75,1.1,0.90,1.77,'rect')
    s.win(((X(0.05),Y(0.68)),(X(0.05),Y(0.32))),0.25,1.1,0.90,1.77,'rect')
    s.win(((X(0.05),Y(0.68)),(X(0.05),Y(0.32))),0.75,1.1,0.90,1.77,'rect')
    s.win(((X(0.05),Y(0.32)),(X(0.95),Y(0.32))),0.167,1.1,2.30,3.17,'rect')
    s.win(((X(0.05),Y(0.32)),(X(0.95),Y(0.32))),0.5,1.1,2.30,3.17,'rect')
    s.win(((X(0.05),Y(0.32)),(X(0.95),Y(0.32))),0.833,1.1,2.30,3.17,'rect')
    s.win(((X(0.95),Y(0.68)),(X(0.05),Y(0.68))),0.167,1.1,2.30,3.17,'rect')
    s.win(((X(0.95),Y(0.68)),(X(0.05),Y(0.68))),0.5,1.1,2.30,3.17,'rect')
    s.win(((X(0.95),Y(0.68)),(X(0.05),Y(0.68))),0.833,1.1,2.30,3.17,'rect')
    s.win(((X(0.95),Y(0.32)),(X(0.95),Y(0.68))),0.25,1.1,2.30,3.17,'rect')
    s.win(((X(0.95),Y(0.32)),(X(0.95),Y(0.68))),0.75,1.1,2.30,3.17,'rect')
    s.win(((X(0.05),Y(0.68)),(X(0.05),Y(0.32))),0.25,1.1,2.30,3.17,'rect')
    s.win(((X(0.05),Y(0.68)),(X(0.05),Y(0.32))),0.75,1.1,2.30,3.17,'rect')
    s.win(((X(0.05),Y(0.32)),(X(0.95),Y(0.32))),0.5,1.7,0.12,2.00,'door')
def finish(s):
    s.band(X(0.05),X(0.95),Y(0.32),Y(0.68),0,0.8,mat='trim',off=0.06)
    s.band(X(0.05),X(0.95),Y(0.32),Y(0.68),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    s.cyl(X(0.22),Y(0.5),min(WD,DP)*0.20,0,EAVE,mat='wall',seg=16); s.cone(X(0.22),Y(0.5),min(WD,DP)*0.22,EAVE,TOTAL,mat='roof',seg=16)
    s.cyl(X(0.78),Y(0.5),min(WD,DP)*0.20,0,EAVE,mat='wall',seg=16); s.cone(X(0.78),Y(0.5),min(WD,DP)*0.22,EAVE,TOTAL,mat='roof',seg=16)
    s.cyl(X(0.22),Y(0.5),0.35,TOTAL-0.7,TOTAL,mat='trim',seg=8); s.cyl(X(0.78),Y(0.5),0.35,TOTAL-0.7,TOTAL,mat='trim',seg=8)
    s.box(X(0.36),X(0.64),Y(0.32-0.02),Y(0.32),EAVE-0.9,EAVE-0.25,mat='trim')
    s.steps(((X(0.05),Y(0.32)),(X(0.95),Y(0.32))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): glazed carhop/counter front with mullions, canopy and sign board, and vertical cedar-slat strips on both barrel fronts.

    # carhop/counter front (S) + cedar-slat barrel fronts
    s.seg((X(0.10),Y(0.32)-0.20),(X(0.90),Y(0.32)-0.20),0.85,2.75,'accent')
    for i in range(15): s.box(X(0.10+0.057*i)-0.07,X(0.10+0.057*i)+0.07,Y(0.32)-0.32,Y(0.32)-0.06,0.8,2.85,mat='trim')
    s.box(X(0.08),X(0.92),Y(0.32)-1.7,Y(0.32)-0.1,2.95,3.22,mat='roof')
    s.box(X(0.34),X(0.66),Y(0.32)-0.55,Y(0.32)-0.2,3.3,4.15,mat='accent')
    s.win(((X(0.05),Y(0.32)-0.22),(X(0.95),Y(0.32)-0.22)),0.5,1.8,0.12,2.7,'door')
    for cx in (0.22,0.78):
        for k in range(-3,4): s.box(X(cx)+k*0.42-0.06,X(cx)+k*0.42+0.06,Y(0.5)-min(WD,DP)*0.20-0.12,Y(0.5)-min(WD,DP)*0.20+0.05,0.2,EAVE-0.2,mat='trim')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.0m, total 6.6m from Section 7/photo proportions; Overture height 4.653288841247559.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
