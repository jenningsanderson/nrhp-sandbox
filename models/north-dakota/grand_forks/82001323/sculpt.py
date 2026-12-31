#!/usr/bin/env python3
"""First National Bank (82001323), 322 DeMers Ave., Grand Forks.
Evidence read/viewed 2026-12-30: First National Bank (1914-15): 5-story flat-roofed brick commercial, approx. square plan, classical detailing, granite base; text + photos viewed.
Match: certain: point-in footprint, score 90, 1003.8m2, Overture height 20.3m. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (-39.83 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='82001323'; NAME='First National Bank'; GERS='4c864433-4100-4280-b16c-abb14e6b9e9f'
ANG=-39.83; EAVE=17.0; TOTAL=18.0
WALL=[0.58, 0.4, 0.32, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.85, 0.82, 0.75, 1]; TEXTURE='brick'
ANCHOR=(-97.0316378000,47.9248248250)
FOOTPRINTS=[{"gersId": '4c864433-4100-4280-b16c-abb14e6b9e9f', "version": 2, "outline": [[-97.0317011, 47.9250248], [-97.0319426, 47.9248331], [-97.0315745, 47.9246249], [-97.031333, 47.9248165], [-97.0317011, 47.9250248]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000d3ef0c64074258c096fe6f3667f647405996f9580b4258c0106157ee60f64740ce380d51054258c09c48d51b5af647404792205c014258c08d26176360f64740d3ef0c64074258c096fe6f3667f64740',-97.0316378000,47.9248248250)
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
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.1,1.1,0.40,3.40,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.3,1.1,0.40,3.40,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.1,0.40,3.40,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.7,1.1,0.40,3.40,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.9,1.1,0.40,3.40,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.1,1.1,0.40,3.40,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.3,1.1,0.40,3.40,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,0.40,3.40,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.7,1.1,0.40,3.40,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.9,1.1,0.40,3.40,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,0.40,3.40,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,0.40,3.40,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,0.40,3.40,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,0.40,3.40,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.1,1.1,4.06,6.02,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.3,1.1,4.06,6.02,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.1,4.06,6.02,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.7,1.1,4.06,6.02,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.9,1.1,4.06,6.02,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.1,1.1,4.06,6.02,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.3,1.1,4.06,6.02,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,4.06,6.02,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.7,1.1,4.06,6.02,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.9,1.1,4.06,6.02,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,4.06,6.02,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,4.06,6.02,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,4.06,6.02,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,4.06,6.02,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.1,1.1,7.22,9.18,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.3,1.1,7.22,9.18,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.1,7.22,9.18,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.7,1.1,7.22,9.18,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.9,1.1,7.22,9.18,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.1,1.1,7.22,9.18,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.3,1.1,7.22,9.18,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,7.22,9.18,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.7,1.1,7.22,9.18,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.9,1.1,7.22,9.18,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,7.22,9.18,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,7.22,9.18,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,7.22,9.18,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,7.22,9.18,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.1,1.1,10.38,12.34,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.3,1.1,10.38,12.34,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.1,10.38,12.34,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.7,1.1,10.38,12.34,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.9,1.1,10.38,12.34,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.1,1.1,10.38,12.34,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.3,1.1,10.38,12.34,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,10.38,12.34,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.7,1.1,10.38,12.34,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.9,1.1,10.38,12.34,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,10.38,12.34,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,10.38,12.34,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,10.38,12.34,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,10.38,12.34,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.1,1.1,13.54,15.50,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.3,1.1,13.54,15.50,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.1,13.54,15.50,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.7,1.1,13.54,15.50,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.9,1.1,13.54,15.50,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.1,1.1,13.54,15.50,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.3,1.1,13.54,15.50,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.5,1.1,13.54,15.50,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.7,1.1,13.54,15.50,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.9,1.1,13.54,15.50,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,13.54,15.50,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,13.54,15.50,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,13.54,15.50,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,13.54,15.50,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.20,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    pass
    s.steps(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): 6-bay S bank front with tall arched banking-hall glazing, pilasters, regular upper-floor sash, granite base, belt course and classical cornice.

    # tall banking-hall glazing + regular upper floors + classical cornice (S)
    for i in range(7): s.box(X(0.06+0.147*i)-0.36,X(0.06+0.147*i)+0.36,Y(0.04)-0.42,Y(0.04)-0.02,0,EAVE,mat='trim')
    for t in (0.133,0.28,0.427,0.573,0.72,0.867):
        s.win(((X(0.04),Y(0.04)-0.24),(X(0.96),Y(0.04)-0.24)),t,2.5,0.5,6.1,'arch')
        for h in (7.3,10.5,13.7): s.win(((X(0.04),Y(0.04)-0.24),(X(0.96),Y(0.04)-0.24)),t,1.6,h,h+2.35,'rect')
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,1.1,mat='roof',off=0.16)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),6.45,7.0,mat='trim',off=0.18)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.2,EAVE+0.65,mat='trim',off=0.28)
    s.brackets(((X(0.04),Y(0.04)-0.32),(X(0.96),Y(0.04)-0.32)),EAVE-0.95,n=18)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 17.0m, total 18.0m from Section 7/photo proportions; Overture height 20.280941009521484.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
