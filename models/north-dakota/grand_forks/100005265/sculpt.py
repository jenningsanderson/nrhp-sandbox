#!/usr/bin/env python3
"""Wilder Elementary School (100005265), 1009 North 3rd St., Grand Forks.
Evidence read/viewed 2026-12-30: Mid-Century Schools MPS: one-story brick flat-roof elementary school. Nomination PDFs placeholders - substitute evidence labelled.
Match: held: point-in 1053.5m2 footprint at 1009 N. 3rd St.; named Wilder School 2249.4m2 footprint 100.2m west flagged as rival/addition. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (49.62 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='100005265'; NAME='Wilder Elementary School'; GERS='e285c557-f9f6-42e7-a1f3-198a2dc8b74e'
ANG=49.62; EAVE=4.4; TOTAL=5.0
WALL=[0.58, 0.36, 0.28, 1]; ROOF=[0.32, 0.32, 0.32, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE='brick'
ANCHOR=(-97.0432773750,47.9329270250)
FOOTPRINTS=[{"gersId": 'e285c557-f9f6-42e7-a1f3-198a2dc8b74e', "version": 1, "outline": [[-97.0434183, 47.9330327], [-97.0436342, 47.9328604], [-97.0432864, 47.9326647], [-97.0429846, 47.9329055], [-97.0431412, 47.9329936], [-97.0431745, 47.932967], [-97.0432636, 47.9330171], [-97.0433162, 47.9329752], [-97.0434183, 47.9330327]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000900000011a38c5dc74258c09e4c929d6df747402d7f19e7ca4258c0e3dd36f867f7474024175234c54258c01b51908e61f74740d3ce7a42c04258c017618a7269f747400dc74ed3c24258c04cb093556cf747405b61fa5ec34258c0a59f70766bf74740ddc6b0d4c44258c0ec8db51a6df74740c5984fb1c54258c052fd39bb6bf7474011a38c5dc74258c09e4c929d6df74740',-97.0432773750,47.9329270250)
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
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.05,1.8,0.90,2.88,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.15,1.8,0.90,2.88,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.25,1.8,0.90,2.88,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.35,1.8,0.90,2.88,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.45,1.8,0.90,2.88,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.65,1.8,0.90,2.88,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.75,1.8,0.90,2.88,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.85,1.8,0.90,2.88,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.95,1.8,0.90,2.88,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.05,1.8,0.90,2.88,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.15,1.8,0.90,2.88,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.25,1.8,0.90,2.88,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.35,1.8,0.90,2.88,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.45,1.8,0.90,2.88,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.55,1.8,0.90,2.88,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.65,1.8,0.90,2.88,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.75,1.8,0.90,2.88,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.85,1.8,0.90,2.88,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.95,1.8,0.90,2.88,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.1,1.8,0.90,2.88,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.3,1.8,0.90,2.88,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.5,1.8,0.90,2.88,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.7,1.8,0.90,2.88,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.9,1.8,0.90,2.88,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.1,1.8,0.90,2.88,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.3,1.8,0.90,2.88,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.5,1.8,0.90,2.88,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.7,1.8,0.90,2.88,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.9,1.8,0.90,2.88,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,2.20,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    s.box(X(0.36),X(0.64),Y(0.04-0.02),Y(0.04),EAVE-0.9,EAVE-0.25,mat='trim')
    s.steps(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): S classroom ribbon with piers and projecting glazed entrance/canopy (rival named-footprint identity split unresolved, still flagged).

    s.seg((X(0.07),Y(0.04)-0.20),(X(0.93),Y(0.04)-0.20),1.35,3.15,'accent')
    for i in range(13): s.box(X(0.07+0.072*i)-0.13,X(0.07+0.072*i)+0.13,Y(0.04)-0.33,Y(0.04)-0.05,0.65,EAVE,mat='trim')
    s.box(X(0.40),X(0.60),Y(0.04)-1.6,Y(0.04),0,3.6,mat='accent')
    s.box(X(0.37),X(0.63),Y(0.04)-2.0,Y(0.04),3.6,3.9,mat='trim')
    s.win(((X(0.40),Y(0.04)-1.65),(X(0.60),Y(0.04)-1.65)),0.5,3.0,0.12,3.2,'door')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.4m, total 5.0m from Section 7/photo proportions; Overture height 4.432486057281494.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
