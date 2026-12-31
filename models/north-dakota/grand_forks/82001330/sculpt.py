#!/usr/bin/env python3
"""Lyons Garage (82001330), 214-218 N. 4th St., Grand Forks.
Evidence read/viewed 2026-12-30: Lyons Garage (1929) Tudor Revival: 1-story flat-roofed rectangular brick auto garage, set back 30ft with concrete apron, crenellated parapet in photo; text + photos viewed.
Match: certain: point-in footprint, score 90, 613.8m2. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (49.23 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='82001330'; NAME='Lyons Garage'; GERS='a9643414-b63d-4aa6-8a24-6998b4bfbad1'
ANG=49.23; EAVE=5.0; TOTAL=5.9
WALL=[0.58, 0.4, 0.32, 1]; ROOF=[0.35, 0.33, 0.3, 1]; ACCENT=[0.82, 0.76, 0.66, 1]; TEXTURE='brick'
ANCHOR=(-97.0342423750,47.9264772500)
FOOTPRINTS=[{"gersId": 'a9643414-b63d-4aa6-8a24-6998b4bfbad1', "version": 1, "outline": [[-97.034255, 47.9263173], [-97.0340087, 47.9265111], [-97.0342298, 47.9266372], [-97.034476, 47.9264434], [-97.034255, 47.9263173]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000005e2ee23b314258c0099cb69091f64740e391d3322d4258c0c4f06cea97f647401de32fd2304258c0e6a03a0c9cf64740cd1fd3da344258c02a4c84b295f647405e2ee23b314258c0099cb69091f64740',-97.0342423750,47.9264772500)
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
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.1,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.3,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.7,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.9,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.1,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.3,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.7,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.9,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,0.90,3.10,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,0.90,3.10,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,2.50,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.25,2.6,0.15,3.2,'door')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,2.6,0.15,3.2,'door')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.75,2.6,0.15,3.2,'door')
    s.steps(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): crenellated parapet merlons on S/E/W, octagonal corner towers with conical caps, four large garage doors and Tudor arched vents.

    # crenellated Tudor parapet, corner towers, large garage doors (S)
    for i in range(14): s.box(X(0.06+0.068*i),X(0.09+0.068*i),Y(0.04)-0.28,Y(0.04)+0.05,EAVE+0.35,EAVE+1.05,mat='wall')
    for i in range(9):
        s.box(X(0.04)-0.28,X(0.04)+0.05,Y(0.08+0.105*i),Y(0.12+0.105*i),EAVE+0.35,EAVE+1.05,mat='wall')
        s.box(X(0.96)-0.05,X(0.96)+0.28,Y(0.08+0.105*i),Y(0.12+0.105*i),EAVE+0.35,EAVE+1.05,mat='wall')
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.1,EAVE+0.4,mat='trim',off=0.20)
    for f in (0.055,0.945):
        s.cyl(X(f),Y(0.06),1.55,0,EAVE+1.5,mat='wall',seg=8)
        s.cone(X(f),Y(0.06),1.85,EAVE+1.5,EAVE+2.9,mat='roof',seg=8)
    for t in (0.20,0.40,0.60,0.80):
        s.win(((X(0.04),Y(0.04)-0.22),(X(0.96),Y(0.04)-0.22)),t,3.5,0.15,3.75,'door')
        s.win(((X(0.04),Y(0.04)-0.24),(X(0.96),Y(0.04)-0.24)),t,1.5,4.05,4.95,'arch')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.0m, total 5.9m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
