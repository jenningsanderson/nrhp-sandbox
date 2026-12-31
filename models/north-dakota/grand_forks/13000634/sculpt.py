#!/usr/bin/env python3
"""Skarsbo Apartments (13000634), 204 & 210 N. 6th St., Grand Forks.
Evidence read/viewed 2026-12-30: Skarsbo Apartments: two nearly identical 3-story Period Revival brick apartment buildings (Ambassador/President) on raised basements + caretaker cottage, diapered contrasting brick, label molds, projecting bays, windows grouped in threes; Section 7 read, Photos placeholder.
Match: certain footprint (point-in, 492.0m2) but complex partial - held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (48.38 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='13000634'; NAME='Skarsbo Apartments'; GERS='416d6617-8152-46e9-8dc2-f8e91f7a2410'
ANG=48.38; EAVE=11.0; TOTAL=11.7
WALL=[0.52, 0.32, 0.26, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.8, 0.72, 0.6, 1]; TEXTURE='brick'
ANCHOR=(-97.0358774000,47.9245672000)
FOOTPRINTS=[{"gersId": '416d6617-8152-46e9-8dc2-f8e91f7a2410', "version": 2, "outline": [[-97.0360964, 47.9245044], [-97.0359419, 47.9244135], [-97.0356584, 47.92463], [-97.0358129, 47.9247209], [-97.0360964, 47.9245044]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000376046674f4258c00981012956f64740974341df4c4258c08e3d7b2e53f64740f9742b3a484258c043739d465af64740989130c24a4258c0beb623415df64740376046674f4258c00981012956f64740',-97.0358774000,47.9245672000)
T,_th=uv_transform(ANG)
UV=[[x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)] for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.04),X(0.96),Y(0.04),Y(0.96),0,EAVE)
    s.prism([(X(0.04),Y(0.04)),(X(0.96),Y(0.04)),(X(0.96),Y(0.96)),(X(0.04),Y(0.96))],EAVE,EAVE+0.35,mat='roof',cap='roof')
def identity(s):
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.1,1.1,0.90,2.93,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.3,1.1,0.90,2.93,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.7,1.1,0.90,2.93,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.9,1.1,0.90,2.93,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.1,1.1,0.90,2.93,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.3,1.1,0.90,2.93,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,0.90,2.93,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.7,1.1,0.90,2.93,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.9,1.1,0.90,2.93,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,0.90,2.93,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,0.90,2.93,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,0.90,2.93,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,0.90,2.93,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.1,1.1,4.17,6.19,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.3,1.1,4.17,6.19,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.1,4.17,6.19,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.7,1.1,4.17,6.19,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.9,1.1,4.17,6.19,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.1,1.1,4.17,6.19,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.3,1.1,4.17,6.19,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,4.17,6.19,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.7,1.1,4.17,6.19,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.9,1.1,4.17,6.19,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,4.17,6.19,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,4.17,6.19,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,4.17,6.19,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,4.17,6.19,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.1,1.1,7.43,9.46,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.3,1.1,7.43,9.46,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.1,7.43,9.46,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.7,1.1,7.43,9.46,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.9,1.1,7.43,9.46,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.1,1.1,7.43,9.46,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.3,1.1,7.43,9.46,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,7.43,9.46,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.7,1.1,7.43,9.46,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.9,1.1,7.43,9.46,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,7.43,9.46,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,7.43,9.46,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,7.43,9.46,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,7.43,9.46,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.20,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    pass
    s.steps(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): three projecting S bays with triple windows and label molds per floor, diapered-brick trim blocks, arched entry (twin/cottage still unmodelled, flagged).

    # projecting bays with triple windows, label molds, diapered brick (S)
    for cx in (0.20,0.50,0.80):
        s.box(X(cx-0.085),X(cx+0.085),Y(0.04)-0.85,Y(0.04),0.7,EAVE-0.4,mat='wall')
        for h in (1.55,4.85,8.15):
            for dt in (-0.055,0,0.055): s.win(((X(0.04),Y(0.04)-0.90),(X(0.96),Y(0.04)-0.90)),cx+dt,0.82,h,h+2.05,'rect')
            s.seg((X(cx-0.085),Y(0.04)-0.95),(X(cx+0.085),Y(0.04)-0.95),h+2.2,h+2.52,'trim')
    for i in range(12):
        for h in (3.95,7.25): s.box(X(0.09+0.075*i)-0.20,X(0.09+0.075*i)+0.20,Y(0.04)-0.24,Y(0.04)-0.05,h,h+0.4,mat='trim')
    s.win(((X(0.04),Y(0.04)-0.22),(X(0.96),Y(0.04)-0.22)),0.5,2.1,0.45,3.7,'arch')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 11.0m, total 11.7m from Section 7/photo proportions; Overture height 11.00548267364502.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
