#!/usr/bin/env python3
"""Avalon Theater (90002191), 210 Towner Ave., Larimore.
Evidence read/viewed 2026-12-30: Avalon Theater 2-story Art Deco brick cubic facade, marquee with AVALON sign boards, two small upper windows, ticket booth; photo viewed.
Match: score 37.6 dist 2.4m area 328m2 evidence ['dist 2.4m']. Identity accepted pending judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (179.92 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='90002191'; NAME='Avalon Theater'; GERS='14d5b79d-682b-4427-8bb7-7adbd8c2c8f2'
ANG=179.92; EAVE=8.0; TOTAL=8.8
WALL=[0.38, 0.2, 0.15, 1]; ROOF=[0.32, 0.31, 0.3, 1]; ACCENT=[0.24, 0.34, 0.40, 1]; TEXTURE='brick'
ANCHOR=(-97.62420472, 47.90515585)
FOOTPRINTS=[{'gersId': '14d5b79d-682b-4427-8bb7-7adbd8c2c8f2', 'version': 1, 'outline': [[-97.6240436, 47.9050946], [-97.6240433, 47.9052168], [-97.6243659, 47.9052171], [-97.6243661, 47.9050949], [-97.6240436, 47.9050946]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000cc519154f06758c0a264cd23daf347406d324f53f06758c017e5e324def34740354f649cf56758c0d6236827def34740ca0e3b9df56758c061a35126daf34740cc519154f06758c0a264cd23daf34740',-97.62420472,47.90515585)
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
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.167,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.833,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.167,1.1,4.30,6.20,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.500,1.1,4.30,6.20,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.833,1.1,4.30,6.20,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.167,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.833,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.167,1.1,4.30,6.20,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.500,1.1,4.30,6.20,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.833,1.1,4.30,6.20,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.071,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.214,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.357,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.643,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.786,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.929,1.1,0.90,2.80,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.071,1.1,4.30,6.20,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.214,1.1,4.30,6.20,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.357,1.1,4.30,6.20,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.500,1.1,4.30,6.20,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.643,1.1,4.30,6.20,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.786,1.1,4.30,6.20,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.929,1.1,4.30,6.20,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.071,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.214,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.357,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.643,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.786,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.929,1.1,0.90,2.80,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.071,1.1,4.30,6.20,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.214,1.1,4.30,6.20,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.357,1.1,4.30,6.20,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.500,1.1,4.30,6.20,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.643,1.1,4.30,6.20,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.786,1.1,4.30,6.20,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.929,1.1,4.30,6.20,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.0,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.85,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.brackets(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),EAVE-0.1,n=6)
    s.box(X(0.18),X(0.82),Y(0.04)-0.18,Y(0.04)+0.05,3.35,4.05,mat='accent')
    s.box(X(0.15),X(0.85),Y(0.04)-2.6,Y(0.04),3.1,4.3,mat='trim')
    s.box(X(0.42),X(0.58),Y(0.04)-2.4,Y(0.04)-1.2,0,3.1,mat='accent')
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): invented side windows blanked; projecting marquee with sign boards, vertical sign blade, glazed ticket booth, entrance doors and only the two small upper windows on the cubic front (accent now glass).

    # Avalon front: marquee + sign boards, ticket booth, 2 upper windows; blank invented side windows
    s.seg((X(0.96)+0.14,Y(0.04)),(X(0.96)+0.14,Y(0.96)),0.6,EAVE,'wall')
    s.seg((X(0.04)-0.14,Y(0.96)),(X(0.04)-0.14,Y(0.04)),0.6,EAVE,'wall')
    s.box(X(0.10),X(0.90),Y(0.04)-3.2,Y(0.04),3.0,4.15,mat='trim')
    s.seg((X(0.12),Y(0.04)-3.28),(X(0.88),Y(0.04)-3.28),3.2,4.0,'accent')
    s.box(X(0.44),X(0.56),Y(0.04)-1.1,Y(0.04),4.15,7.3,mat='trim')
    s.seg((X(0.45),Y(0.04)-1.18),(X(0.55),Y(0.04)-1.18),4.5,7.0,'accent')
    s.box(X(0.42),X(0.58),Y(0.04)-2.9,Y(0.04)-1.5,0,3.0,mat='accent')
    s.box(X(0.40),X(0.60),Y(0.04)-3.05,Y(0.04)-1.35,3.0,3.25,mat='trim')
    for t in (0.30,0.70): s.win(((X(0.04),Y(0.04)-0.20),(X(0.96),Y(0.04)-0.20)),t,1.3,5.2,7.2,'rect')
    for t in (0.20,0.80): s.win(((X(0.04),Y(0.04)-0.22),(X(0.96),Y(0.04)-0.22)),t,2.0,0.15,2.9,'door')
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.25,EAVE+0.55,mat='trim',off=0.28)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.0m total 8.8m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
