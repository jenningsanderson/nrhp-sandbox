#!/usr/bin/env python3
"""Grand Forks County Courthouse (80002913), S. 5th St, Grand Forks.
Evidence read/viewed 2026-12-30: Grand Forks County Courthouse (1913-14, Buechner & Orth), white limestone Classical Revival, massive cast-iron dome, richly decorated; text + photos viewed (dome photo).
Match: certain: point-in named footprint, score 115, 1512.6m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (50.67 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate (no stage-4; separate judge follows, no self-judging)."""
import math, sys
from pathlib import Path
REF='80002913'; NAME='Grand Forks County Courthouse'; GERS='2ad42600-d23f-4180-9bfa-f737314c3e34'
ANG=50.67; EAVE=13.0; TOTAL=25.0
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.45, 0.48, 0.5, 1]; ACCENT=[0.92, 0.9, 0.85, 1]; TEXTURE='stone'
ANCHOR=(-97.0296356375,47.9226987625)
FOOTPRINTS=[{"gersId": '2ad42600-d23f-4180-9bfa-f737314c3e34', "version": 1, "outline": [[-97.0297828, 47.9229839], [-97.0300426, 47.9227688], [-97.0298369, 47.9226611], [-97.0297251, 47.9225976], [-97.029541, 47.9224852], [-97.029408, 47.9225852], [-97.0292651, 47.9226927], [-97.0294836, 47.9228156], [-97.0297828, 47.9229839]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000effe1df6e74158c0059e205624f64740281fcc37ec4158c074e2bc491df64740b36d07d9e84158c04ce548c219f64740b3171b04e74158c01eaf9bad17f647400839efffe34158c0a285bafe13f64740698f17d2e14158c006e3964517f6474082dab97adf4158c004615dcb1af647402d712e0fe34158c08b1e53d21ef64740effe1df6e74158c0059e205624f64740',-97.0296356375,47.9226987625)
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
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.071,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.214,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.357,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.643,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.786,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.929,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.071,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.214,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.357,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.643,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.786,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.929,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.167,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.5,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.833,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.167,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.5,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.833,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.071,1.1,4.83,7.03,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.214,1.1,4.83,7.03,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.357,1.1,4.83,7.03,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.1,4.83,7.03,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.643,1.1,4.83,7.03,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.786,1.1,4.83,7.03,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.929,1.1,4.83,7.03,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.071,1.1,4.83,7.03,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.214,1.1,4.83,7.03,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.357,1.1,4.83,7.03,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,4.83,7.03,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.643,1.1,4.83,7.03,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.786,1.1,4.83,7.03,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.929,1.1,4.83,7.03,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.167,1.1,4.83,7.03,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.5,1.1,4.83,7.03,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.833,1.1,4.83,7.03,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.167,1.1,4.83,7.03,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.5,1.1,4.83,7.03,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.833,1.1,4.83,7.03,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.071,1.1,8.77,10.97,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.214,1.1,8.77,10.97,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.357,1.1,8.77,10.97,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.1,8.77,10.97,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.643,1.1,8.77,10.97,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.786,1.1,8.77,10.97,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.929,1.1,8.77,10.97,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.071,1.1,8.77,10.97,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.214,1.1,8.77,10.97,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.357,1.1,8.77,10.97,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,8.77,10.97,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.643,1.1,8.77,10.97,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.786,1.1,8.77,10.97,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.929,1.1,8.77,10.97,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.167,1.1,8.77,10.97,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.5,1.1,8.77,10.97,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.833,1.1,8.77,10.97,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.167,1.1,8.77,10.97,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.5,1.1,8.77,10.97,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.833,1.1,8.77,10.97,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.20,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    s.cyl(X(0.5),Y(0.5),min(WD,DP)*0.20,EAVE,EAVE+4.5,mat='wall',seg=12); s.cone(X(0.5),Y(0.5),min(WD,DP)*0.23,EAVE+4.5,TOTAL-1.2,mat='roof',seg=12); s.cyl(X(0.5),Y(0.5),0.5,TOTAL-1.2,TOTAL,mat='trim',seg=8)
    s.box(X(0.38),X(0.62),Y(0.04-0.10),Y(0.04),EAVE*0.62,EAVE*0.68,mat='trim')
    [s.column(X(x),Y(0.04-0.07),0,EAVE*0.62,r=0.22) for x in (0.40,0.47,0.53,0.60)]
    s.steps(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
def build():
    s=make(); massing(s); identity(s); finish(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 13.0m, total 25.0m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
