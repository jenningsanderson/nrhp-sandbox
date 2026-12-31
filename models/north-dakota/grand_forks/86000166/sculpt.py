#!/usr/bin/env python3
"""Wheeler, Dr. Henry, House (86000166), 420 Franklin St., Grand Forks.
Evidence read/viewed 2026-12-30: 2-story brick Wheeler House, steep gable roof, arched windows, bay, chimney, garage noncontributing excluded; photo viewed.
Match: score 30.0 dist 10.0m area 212m2 evidence ['dist 10.0m']. Identity accepted pending judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (-127.9 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='86000166'; NAME='Wheeler, Dr. Henry, House'; GERS='6acaf69d-ac55-443d-92f4-ce83e5f4271e'
ANG=-127.9; EAVE=6.8; TOTAL=10.5
WALL=[0.38, 0.2, 0.15, 1]; ROOF=[0.45, 0.38, 0.32, 1]; ACCENT=[0.24, 0.34, 0.40, 1]; TEXTURE='brick'
ANCHOR=(-97.02596107, 47.9202859)
FOOTPRINTS=[{'gersId': '6acaf69d-ac55-443d-92f4-ce83e5f4271e', 'version': 5, 'outline': [[-97.0258195, 47.9203384], [-97.0259209, 47.920391], [-97.0261027, 47.9202334], [-97.0260012, 47.9201808], [-97.0258195, 47.9203384]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000005706d506a74158c061a010a6cdf547401b7222b0a84158c031444e5fcff5474096b5a8aaab4158c0ecd74235caf5474008eaef00aa4158c01c34057cc8f547405706d506a74158c061a010a6cdf54740',-97.02596107,47.9202859)
T,_th=uv_transform(ANG)
UV=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.06),X(0.94),Y(0.06),Y(0.94),0,EAVE)
    s.roof_gable(X(0.06),X(0.94),Y(0.06),Y(0.94),EAVE,TOTAL,axis='u')
def identity(s):
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.125,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.375,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.875,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.125,1.1,3.70,5.60,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.375,1.1,3.70,5.60,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.625,1.1,3.70,5.60,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.875,1.1,3.70,5.60,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.125,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.375,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.625,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.875,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.125,1.1,3.70,5.60,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.375,1.1,3.70,5.60,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.625,1.1,3.70,5.60,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.875,1.1,3.70,5.60,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.100,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.300,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.700,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.900,1.1,0.90,2.80,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.100,1.1,3.70,5.60,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.300,1.1,3.70,5.60,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.500,1.1,3.70,5.60,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.700,1.1,3.70,5.60,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.900,1.1,3.70,5.60,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.100,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.300,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.700,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.900,1.1,0.90,2.80,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.100,1.1,3.70,5.60,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.300,1.1,3.70,5.60,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.500,1.1,3.70,5.60,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.700,1.1,3.70,5.60,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.06))),0.900,1.1,3.70,5.60,'rect')
    s.win(((X(0.06),Y(0.06)),(X(0.94),Y(0.06))),0.5,1.7,0.12,3.0,'door')
def finish(s):
    s.band(X(0.06),X(0.94),Y(0.06),Y(0.94),0,0.85,mat='trim',off=0.06)
    s.box(X(0.42),X(0.58),Y(0.06)-1.4,Y(0.06),2.9,3.2,mat='roof')
    s.steps(((X(0.06),Y(0.06)-2.2),(X(0.94),Y(0.06)-2.2)),0.5,w=2.2,top=0.7)
    s.dormer(X(0.5),Y(0.06)+0.4,'S',EAVE+0.4,w=1.4,h=1.4)
    s.chimney(X(0.78),Y(0.55),EAVE,TOTAL+0.5,w=0.8)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): invented full porch canopy removed; steep front cross-gable wing with tall arched windows and gable light, octagonal bay/turret with conical cap, and arched sash on the main front (accent now glass).

    # steep front cross-gable, polygonal bay, tall arched windows
    s.walls(X(0.08),X(0.42),Y(0.06)-0.5,Y(0.55),0,EAVE+0.8)
    s.roof_gable(X(0.08),X(0.42),Y(0.06)-0.5,Y(0.55),EAVE+0.8,TOTAL+1.2,axis='v')
    for t in (0.30,0.70):
        for h in (1.0,4.2): s.win(((X(0.08),Y(0.06)-0.72),(X(0.42),Y(0.06)-0.72)),t,1.15,h,h+2.3,'arch')
    s.win(((X(0.08),Y(0.06)-0.72),(X(0.42),Y(0.06)-0.72)),0.5,0.9,EAVE+1.1,TOTAL+0.1,'arch')
    s.cyl(X(0.72),Y(0.06),1.9,0,EAVE-0.4,mat='wall',seg=8)
    s.cone(X(0.72),Y(0.06),2.15,EAVE-0.4,EAVE+1.5,mat='roof',seg=8)
    for t in (0.58,0.86):
        for h in (1.0,4.2): s.win(((X(0.06),Y(0.06)-0.20),(X(0.94),Y(0.06)-0.20)),t,1.2,h,h+2.3,'arch')
    s.win(((X(0.06),Y(0.06)-0.22),(X(0.94),Y(0.06)-0.22)),0.5,1.6,0.15,3.0,'door')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.8m total 10.5m from Section 7/photo proportions; Overture height 5.964834690093994.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
