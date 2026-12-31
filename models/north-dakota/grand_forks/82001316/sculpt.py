#!/usr/bin/env python3
"""Building at 205 DeMers Ave. (82001316), 205 DeMers Ave., Grand Forks.
Evidence read/viewed 2026-12-30: Building at 205 DeMers Ave.: 3-story flat-roofed rectangular brick commercial structure, north main facade; text read, Photos placeholder.
Match: held merged: named St. John's Block 1248.7m2 at 32.1m contains the 25x50ft lot; strip interpreted. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (47.27 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='82001316'; NAME='Building at 205 DeMers Ave.'; GERS='be6fd2ce-212f-486c-b6b3-6bfef57ad371'
ANG=47.27; EAVE=10.0; TOTAL=10.7
WALL=[0.55, 0.36, 0.29, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE='brick'
ANCHOR=(-97.0304705000,47.9256680000)
FOOTPRINTS=[{"gersId": 'be6fd2ce-212f-486c-b6b3-6bfef57ad371', "version": 1, "outline": [[-97.0304038, 47.9259048], [-97.0308088, 47.925591], [-97.0305444, 47.9254341], [-97.030125, 47.9257421], [-97.0304038, 47.9259048]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000025abc722f24158c0ce9a690c84f64740751b79c5f84158c0683c11c479f64740dcc47f70f44158c0350de59f74f64740b0726891ed4158c0e30396b77ef6474025abc722f24158c0ce9a690c84f64740',-97.0304705000,47.9256680000)
T,_th=uv_transform(ANG)
UV=[[x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)] for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.0),X(0.3),Y(0.05),Y(0.95),0,EAVE)
    s.prism([(X(0.0),Y(0.05)),(X(0.3),Y(0.05)),(X(0.3),Y(0.95)),(X(0.0),Y(0.95))],EAVE,EAVE+0.35,mat='roof',cap='roof')
def identity(s):
    s.win(((X(0.0),Y(0.05)),(X(0.3),Y(0.05))),0.167,1.1,0.40,3.40,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.3),Y(0.05))),0.5,1.1,0.40,3.40,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.3),Y(0.05))),0.833,1.1,0.40,3.40,'rect')
    s.win(((X(0.3),Y(0.95)),(X(0.0),Y(0.95))),0.167,1.1,0.40,3.40,'rect')
    s.win(((X(0.3),Y(0.95)),(X(0.0),Y(0.95))),0.5,1.1,0.40,3.40,'rect')
    s.win(((X(0.3),Y(0.95)),(X(0.0),Y(0.95))),0.833,1.1,0.40,3.40,'rect')
    s.win(((X(0.3),Y(0.05)),(X(0.3),Y(0.95))),0.25,1.1,0.40,3.40,'rect')
    s.win(((X(0.3),Y(0.05)),(X(0.3),Y(0.95))),0.75,1.1,0.40,3.40,'rect')
    s.win(((X(0.0),Y(0.95)),(X(0.0),Y(0.05))),0.25,1.1,0.40,3.40,'rect')
    s.win(((X(0.0),Y(0.95)),(X(0.0),Y(0.05))),0.75,1.1,0.40,3.40,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.3),Y(0.05))),0.167,1.1,3.83,5.65,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.3),Y(0.05))),0.5,1.1,3.83,5.65,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.3),Y(0.05))),0.833,1.1,3.83,5.65,'rect')
    s.win(((X(0.3),Y(0.95)),(X(0.0),Y(0.95))),0.167,1.1,3.83,5.65,'rect')
    s.win(((X(0.3),Y(0.95)),(X(0.0),Y(0.95))),0.5,1.1,3.83,5.65,'rect')
    s.win(((X(0.3),Y(0.95)),(X(0.0),Y(0.95))),0.833,1.1,3.83,5.65,'rect')
    s.win(((X(0.3),Y(0.05)),(X(0.3),Y(0.95))),0.25,1.1,3.83,5.65,'rect')
    s.win(((X(0.3),Y(0.05)),(X(0.3),Y(0.95))),0.75,1.1,3.83,5.65,'rect')
    s.win(((X(0.0),Y(0.95)),(X(0.0),Y(0.05))),0.25,1.1,3.83,5.65,'rect')
    s.win(((X(0.0),Y(0.95)),(X(0.0),Y(0.05))),0.75,1.1,3.83,5.65,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.3),Y(0.05))),0.167,1.1,6.77,8.59,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.3),Y(0.05))),0.5,1.1,6.77,8.59,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.3),Y(0.05))),0.833,1.1,6.77,8.59,'rect')
    s.win(((X(0.3),Y(0.95)),(X(0.0),Y(0.95))),0.167,1.1,6.77,8.59,'rect')
    s.win(((X(0.3),Y(0.95)),(X(0.0),Y(0.95))),0.5,1.1,6.77,8.59,'rect')
    s.win(((X(0.3),Y(0.95)),(X(0.0),Y(0.95))),0.833,1.1,6.77,8.59,'rect')
    s.win(((X(0.3),Y(0.05)),(X(0.3),Y(0.95))),0.25,1.1,6.77,8.59,'rect')
    s.win(((X(0.3),Y(0.05)),(X(0.3),Y(0.95))),0.75,1.1,6.77,8.59,'rect')
    s.win(((X(0.0),Y(0.95)),(X(0.0),Y(0.05))),0.25,1.1,6.77,8.59,'rect')
    s.win(((X(0.0),Y(0.95)),(X(0.0),Y(0.05))),0.75,1.1,6.77,8.59,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.3),Y(0.05))),0.5,1.7,0.12,3.20,'door')
def finish(s):
    s.band(X(0.0),X(0.3),Y(0.05),Y(0.95),0,0.8,mat='trim',off=0.06)
    s.band(X(0.0),X(0.3),Y(0.05),Y(0.95),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    pass
    s.steps(((X(0.0),Y(0.05)),(X(0.3),Y(0.05))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): north main facade with 3-bay storefront, awning, sign band, pilasters, regular upper sash and cornice (merged strip identity still flagged).

    # north main facade (N edge of strip): storefront, awning, upper bays, cornice
    for t in (0.22,0.5,0.78):
        s.win(((X(0.0),Y(0.95)+0.20),(X(0.30),Y(0.95)+0.20)),t,2.6,0.35,3.35,'rect')
        for h in (4.25,7.25): s.win(((X(0.0),Y(0.95)+0.20),(X(0.30),Y(0.95)+0.20)),t,1.45,h,h+2.1,'rect')
    s.box(X(0.015),X(0.285),Y(0.95)+0.1,Y(0.95)+1.35,3.55,3.78,mat='roof')
    s.seg((X(0.0),Y(0.95)+0.24),(X(0.30),Y(0.95)+0.24),3.9,4.4,'accent')
    for i in range(4): s.box(X(0.075*i)-0.26,X(0.075*i)+0.26,Y(0.95),Y(0.95)+0.32,0,EAVE,mat='trim')
    s.band(X(0.0),X(0.30),Y(0.05),Y(0.95),EAVE-0.15,EAVE+0.5,mat='trim',off=0.22)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.0m, total 10.7m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
