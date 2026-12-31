#!/usr/bin/env python3
"""Wells--Denbrook Architects Office Building (14000900), 1701 Cherry St., Grand Forks.
Evidence read/viewed 2026-12-30: Wells-Denbrook Architects Office (1954) Mid-Century Desert Modern, 42.5x30ft, varied brick/CMU, ribbon glass, exposed wood frame, open porch/veranda, low-slope membrane roof, stone trim; Section 7 read, Photos placeholder.
Match: reassigned: 128.1m2 at 14.7m matches 118m2 documented plan; 44.8m2 at 1.9m rejected. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (-1.33 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='14000900'; NAME='Wells--Denbrook Architects Office Building'; GERS='0ac782c8-b94b-40cb-8a57-4f9f5b071293'
ANG=-1.33; EAVE=3.6; TOTAL=4.3
WALL=[0.6, 0.42, 0.32, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.28, 0.38, 0.44, 1]; TEXTURE='brick'
ANCHOR=(-97.0344023000,47.9022003500)
FOOTPRINTS=[{"gersId": '0ac782c8-b94b-40cb-8a57-4f9f5b071293', "version": 2, "outline": [[-97.0343085, 47.9021584], [-97.0343057, 47.9022393], [-97.0344961, 47.9022423], [-97.0344989, 47.9021614], [-97.0343085, 47.9021584]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000635e471c324258c0e5e72bed79f3474040e48810324258c03d55cf937cf34740bb55212f354258c0aec8f9ac7cf34740dfcfdf3a354258c0565b56067af34740635e471c324258c0e5e72bed79f34740',-97.0344023000,47.9022003500)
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
    s.roof_shed_v(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE,TOTAL)
def identity(s):
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.083,1.8,0.90,2.39,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.25,1.8,0.90,2.39,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.417,1.8,0.90,2.39,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.75,1.8,0.90,2.39,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.917,1.8,0.90,2.39,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.083,1.8,0.90,2.39,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.25,1.8,0.90,2.39,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.417,1.8,0.90,2.39,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.583,1.8,0.90,2.39,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.75,1.8,0.90,2.39,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.917,1.8,0.90,2.39,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.167,1.8,0.90,2.39,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.5,1.8,0.90,2.39,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.833,1.8,0.90,2.39,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.167,1.8,0.90,2.39,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.5,1.8,0.90,2.39,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.833,1.8,0.90,2.39,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,1.80,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    s.box(X(0.25),X(0.75),Y(0.04-0.12),Y(0.04),2.9,3.15,mat='roof')
    [s.column(X(x),Y(0.04-0.09),0,2.9,r=0.12) for x in (0.28,0.42,0.58,0.72)]
    s.steps(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): full S ribbon glass with exposed dark frame posts/beam, stone corner trim and enlarged open porch (accent now glass).

    # ribbon glass, exposed frame, stone trim, open porch (S)
    s.seg((X(0.07),Y(0.04)-0.20),(X(0.93),Y(0.04)-0.20),0.85,3.05,'accent')
    for i in range(9): s.box(X(0.07+0.1075*i)-0.11,X(0.07+0.1075*i)+0.11,Y(0.04)-0.36,Y(0.04)-0.02,0.3,3.55,mat='roof')
    s.box(X(0.05),X(0.95),Y(0.04)-0.42,Y(0.04)-0.02,3.35,3.62,mat='roof')
    for f in (0.10,0.90): s.box(X(f)-0.42,X(f)+0.42,Y(0.04)-0.38,Y(0.04)-0.02,0.25,3.35,mat='trim')
    s.box(X(0.18),X(0.82),Y(0.04)-1.85,Y(0.04)-0.1,3.05,3.30,mat='roof')
    for f in (0.22,0.38,0.62,0.78): s.column(X(f),Y(0.04)-1.65,0,3.05,r=0.10)
    s.win(((X(0.04),Y(0.04)-0.24),(X(0.96),Y(0.04)-0.24)),0.5,1.7,0.12,2.85,'door')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m, total 4.3m from Section 7/photo proportions; Overture height 4.31663179397583.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
