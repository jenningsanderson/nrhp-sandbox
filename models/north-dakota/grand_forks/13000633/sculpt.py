#!/usr/bin/env python3
"""Hariman Sanatorium (13000633), 2002 University Ave., Grand Forks.
Evidence read/viewed 2026-12-30: Hariman Sanatorium: 3-story rectangular tan brick (Red River Brick) with red-brick belt courses, concrete foundation/raised basement, rubber membrane roof, 34x52ft, faces south; Section 7 read, Photos placeholder.
Match: assumptive: 225.3m2 at 13.8m, only building of sanatorium scale at 2002 University Ave.. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (0.38 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='13000633'; NAME='Hariman Sanatorium'; GERS='b1de6d19-9ebe-406f-8bd6-2ad38a1b3bdc'
ANG=0.38; EAVE=9.5; TOTAL=10.2
WALL=[0.72, 0.58, 0.42, 1]; ROOF=[0.3, 0.3, 0.3, 1]; ACCENT=[0.55, 0.3, 0.24, 1]; TEXTURE='brick'
ANCHOR=(-97.0556493750,47.9226006500)
FOOTPRINTS=[{"gersId": 'b1de6d19-9ebe-406f-8bd6-2ad38a1b3bdc', "version": 4, "outline": [[-97.0557506, 47.9226676], [-97.0557493, 47.9225328], [-97.0555481, 47.9225337], [-97.0555495, 47.9226685], [-97.0557506, 47.9226676]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000dfeef66a914358c0168acff819f6474098118365914358c060be068e15f64740b7369e198e4358c09c7a939515f64740c9737d1f8e4358c052465c001af64740dfeef66a914358c0168acff819f64740',-97.0556493750,47.9226006500)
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
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.125,1.1,0.90,2.62,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.375,1.1,0.90,2.62,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.875,1.1,0.90,2.62,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.125,1.1,0.90,2.62,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.375,1.1,0.90,2.62,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.625,1.1,0.90,2.62,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.875,1.1,0.90,2.62,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,0.90,2.62,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,0.90,2.62,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,0.90,2.62,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,0.90,2.62,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.125,1.1,3.67,5.38,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.375,1.1,3.67,5.38,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.625,1.1,3.67,5.38,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.875,1.1,3.67,5.38,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.125,1.1,3.67,5.38,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.375,1.1,3.67,5.38,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.625,1.1,3.67,5.38,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.875,1.1,3.67,5.38,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,3.67,5.38,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,3.67,5.38,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,3.67,5.38,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,3.67,5.38,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.125,1.1,6.43,8.15,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.375,1.1,6.43,8.15,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.625,1.1,6.43,8.15,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.875,1.1,6.43,8.15,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.125,1.1,6.43,8.15,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.375,1.1,6.43,8.15,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.625,1.1,6.43,8.15,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.875,1.1,6.43,8.15,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,6.43,8.15,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,6.43,8.15,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,6.43,8.15,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,6.43,8.15,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.20,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    pass
    s.steps(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): red-brick belt courses at each floor, raised-basement band, regular 4-bay x 3-story S sash and arched entry with steps (oversize footprint still flagged).

    # red-brick belt courses, raised basement, regular S front (faces south)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,1.25,mat='roof',off=0.14)
    for h in (3.15,6.25,9.0): s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),h,h+0.42,mat='accent',off=0.13)
    for t in (0.17,0.39,0.61,0.83):
        for h in (1.55,4.55,7.55): s.win(((X(0.04),Y(0.04)-0.20),(X(0.96),Y(0.04)-0.20)),t,1.25,h,h+1.95,'rect')
    s.win(((X(0.04),Y(0.04)-0.22),(X(0.96),Y(0.04)-0.22)),0.5,2.0,0.55,3.55,'arch')
    s.steps(((X(0.04),Y(0.04)-0.2),(X(0.96),Y(0.04)-0.2)),0.5,w=3.2,top=0.85,n=4)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 9.5m, total 10.2m from Section 7/photo proportions; Overture height 6.507692813873291.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
