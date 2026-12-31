#!/usr/bin/env python3
"""Building at 312 Kittson Ave. (82001317), 312 Kittson Ave., Grand Forks.
Evidence read/viewed 2026-12-30: Building at 312 Kittson Ave.: 2-story commercial vernacular with classical detailing over basement, Hebron brick front/corners, stretcher bond; text read, Photos placeholder.
Match: reassigned: 90.2m2 footprint at 13.4m matches 18x50ft=83.6m2; 919/1140m2 merged blocks rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (-39.99 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='82001317'; NAME='Building at 312 Kittson Ave.'; GERS='8ee067f3-66e1-4609-a763-2609055d6e05'
ANG=-39.99; EAVE=7.5; TOTAL=8.2
WALL=[0.62, 0.42, 0.3, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE='brick'
ANCHOR=(-97.0297020750,47.9241720250)
FOOTPRINTS=[{"gersId": '8ee067f3-66e1-4609-a763-2609055d6e05', "version": 1, "outline": [[-97.0298107, 47.9241991], [-97.0296416, 47.924107], [-97.0295949, 47.9241437], [-97.0297611, 47.9242383], [-97.0298107, 47.9241991]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000008964236be84158c00fbff6274cf6474079a6e1a5e54158c099805f2349f6474038e801e2e44158c0f8263c574af647405acc199be74158c0f61acc704df647408964236be84158c00fbff6274cf64740',-97.0297020750,47.9241720250)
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
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.25,1.1,0.40,3.38,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.75,1.1,0.40,3.38,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.25,1.1,0.40,3.38,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.75,1.1,0.40,3.38,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,0.40,3.38,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,0.40,3.38,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,0.40,3.38,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,0.40,3.38,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.25,1.1,4.05,6.00,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.75,1.1,4.05,6.00,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.25,1.1,4.05,6.00,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.75,1.1,4.05,6.00,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,4.05,6.00,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,4.05,6.00,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,4.05,6.00,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,4.05,6.00,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.20,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    pass
    s.steps(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): classical S front with pilasters, entablature, 4-bay storefront/upper sash, sign band and basement band.

    # classical Hebron-brick front (S): pilasters, entablature, storefront
    for i in range(5): s.box(X(0.06+0.22*i)-0.30,X(0.06+0.22*i)+0.30,Y(0.04)-0.38,Y(0.04)-0.02,0,EAVE,mat='trim')
    s.box(X(0.04),X(0.96),Y(0.04)-0.45,Y(0.04)-0.02,EAVE-0.85,EAVE+0.35,mat='trim')
    for t in (0.17,0.39,0.61,0.83):
        s.win(((X(0.04),Y(0.04)-0.22),(X(0.96),Y(0.04)-0.22)),t,2.3,0.35,3.15,'rect')
        s.win(((X(0.04),Y(0.04)-0.22),(X(0.96),Y(0.04)-0.22)),t,1.4,4.15,6.45,'rect')
    s.seg((X(0.05),Y(0.04)-0.26),(X(0.95),Y(0.04)-0.26),3.35,3.85,'accent')
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.95,mat='roof',off=0.14)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.5m, total 8.2m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
