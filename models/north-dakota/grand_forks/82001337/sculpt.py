#!/usr/bin/env python3
"""Speed Printing (82001337), 220 S. 3rd St., Grand Forks.
Evidence read/viewed 2026-12-30: 2-story early frame vernacular Speed Printing, flat roof, plain side wall sparse small windows, sign boards; photo viewed.
Match: score 39.0 dist 1.0m area 139m2 evidence ['dist 1.0m']. Identity accepted pending judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (-122.05 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='82001337'; NAME='Speed Printing'; GERS='438e5c29-1b30-4f49-93d7-d550530b84c0'
ANG=-122.05; EAVE=6.5; TOTAL=7.0
WALL=[0.80, 0.76, 0.68, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.24, 0.34, 0.40, 1]; TEXTURE='siding'
ANCHOR=(-97.02687895, 47.9229142)
FOOTPRINTS=[{'gersId': '438e5c29-1b30-4f49-93d7-d550530b84c0', 'version': 1, 'outline': [[-97.0267678, 47.9229762], [-97.0268452, 47.9230084], [-97.0269901, 47.9228522], [-97.0269127, 47.92282], [-97.0267678, 47.9229762]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000007f654a90b64158c041fe881524f647407e03eed4b74158c076f7a52325f647403634af34ba4158c05505590520f6474036960bf0b84158c0200c3cf71ef647407f654a90b64158c041fe881524f64740',-97.02687895,47.9229142)
T,_th=uv_transform(ANG)
UV=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.04),X(0.96),Y(0.04),Y(0.96),0,EAVE)
    s.box(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE,EAVE+0.45,mat='roof')
def identity(s):
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.125,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.375,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.875,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.125,1.1,3.55,5.45,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.375,1.1,3.55,5.45,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.625,1.1,3.55,5.45,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.875,1.1,3.55,5.45,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.125,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.375,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.625,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.875,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.125,1.1,3.55,5.45,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.375,1.1,3.55,5.45,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.625,1.1,3.55,5.45,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.875,1.1,3.55,5.45,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.083,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.250,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.417,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.583,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.750,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.917,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.083,1.1,3.55,5.45,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.250,1.1,3.55,5.45,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.417,1.1,3.55,5.45,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.583,1.1,3.55,5.45,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.750,1.1,3.55,5.45,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.917,1.1,3.55,5.45,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.083,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.250,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.417,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.583,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.750,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.917,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.083,1.1,3.55,5.45,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.250,1.1,3.55,5.45,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.417,1.1,3.55,5.45,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.583,1.1,3.55,5.45,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.750,1.1,3.55,5.45,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.917,1.1,3.55,5.45,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.0,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.85,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.brackets(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),EAVE-0.1,n=8)
    s.box(X(0.18),X(0.82),Y(0.04)-0.18,Y(0.04)+0.05,3.35,4.05,mat='accent')
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): frame building corrected to light siding texture/palette, invented window grid blanked to the plain side wall with only sparse small regular windows and a door, and legible sign boards on the side and end (accent now glass).

    # plain frame side wall: blank invented grid, sparse small windows, sign boards
    s.seg((X(0.96),Y(0.04)-0.14),(X(0.04),Y(0.04)-0.14),0.6,EAVE,'wall')
    s.seg((X(0.04),Y(0.96)+0.14),(X(0.96),Y(0.96)+0.14),0.6,EAVE,'wall')
    for t in (0.16,0.42,0.68):
        s.win(((X(0.04),Y(0.04)-0.22),(X(0.96),Y(0.04)-0.22)),t,0.95,4.3,5.6,'rect')
    s.win(((X(0.04),Y(0.04)-0.22),(X(0.96),Y(0.04)-0.22)),0.30,1.0,1.4,2.7,'rect')
    s.win(((X(0.04),Y(0.04)-0.22),(X(0.96),Y(0.04)-0.22)),0.86,1.5,0.12,2.6,'door')
    s.seg((X(0.66),Y(0.04)-0.30),(X(0.94),Y(0.04)-0.30),3.1,4.15,'trim')
    s.seg((X(0.68),Y(0.04)-0.36),(X(0.92),Y(0.04)-0.36),3.3,3.95,'accent')
    s.seg((X(0.96)+0.30,Y(0.20)),(X(0.96)+0.30,Y(0.80)),3.4,4.6,'trim')
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.25,EAVE+0.35,mat='trim',off=0.22)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 6.5m total 7.0m from Section 7/photo proportions; Overture height 3.684953451156616.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
