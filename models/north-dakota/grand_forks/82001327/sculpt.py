#!/usr/bin/env python3
"""Grand Forks Mercantile Co. (82001327), 124 N. 3rd St., Grand Forks.
Evidence read/viewed 2026-12-30: Grand Forks Mercantile Co., 124 N. 3rd St.: 3-story rectangular flat-roofed brick Italianate commercial, ornamented brick detailing, 3 front bays/4 side; text + photos viewed (arched upper windows).
Match: held merged: 1598.7m2 at 5.9m is merged Mercantile block shared with 04000700; western strip interpreted, shared GERS grouped. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (-39.48 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='82001327'; NAME='Grand Forks Mercantile Co.'; GERS='759db213-3c3c-4516-b1fb-1b8ede212560'
ANG=-39.48; EAVE=10.5; TOTAL=11.3
WALL=[0.78, 0.68, 0.55, 1]; ROOF=[0.32, 0.3, 0.3, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE='brick'
ANCHOR=(-97.0322565750,47.9265607750)
FOOTPRINTS=[{"gersId": '759db213-3c3c-4516-b1fb-1b8ede212560', "version": 1, "outline": [[-97.032663, 47.9266163], [-97.032102, 47.9263029], [-97.0318502, 47.9265052], [-97.0324111, 47.9268187], [-97.032663, 47.9266163]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000500000083328d26174258c06338e85c9bf64740b7088cf50d4258c051d8ea1791f64740bfd76bd5094258c077c9eeb897f64740c1a10106134258c01ee9c2fea1f6474083328d26174258c06338e85c9bf64740',-97.0322565750,47.9265607750)
T,_th=uv_transform(ANG)
UV=[[x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)] for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.0),X(0.35),Y(0.05),Y(0.95),0,EAVE)
    s.prism([(X(0.0),Y(0.05)),(X(0.35),Y(0.05)),(X(0.35),Y(0.95)),(X(0.0),Y(0.95))],EAVE,EAVE+0.35,mat='roof',cap='roof')
def identity(s):
    s.win(((X(0.0),Y(0.05)),(X(0.35),Y(0.05))),0.125,1.1,0.40,3.40,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.35),Y(0.05))),0.375,1.1,0.40,3.40,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.35),Y(0.05))),0.625,1.1,0.40,3.40,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.35),Y(0.05))),0.875,1.1,0.40,3.40,'rect')
    s.win(((X(0.35),Y(0.95)),(X(0.0),Y(0.95))),0.125,1.1,0.40,3.40,'rect')
    s.win(((X(0.35),Y(0.95)),(X(0.0),Y(0.95))),0.375,1.1,0.40,3.40,'rect')
    s.win(((X(0.35),Y(0.95)),(X(0.0),Y(0.95))),0.625,1.1,0.40,3.40,'rect')
    s.win(((X(0.35),Y(0.95)),(X(0.0),Y(0.95))),0.875,1.1,0.40,3.40,'rect')
    s.win(((X(0.35),Y(0.05)),(X(0.35),Y(0.95))),0.25,1.1,0.40,3.40,'rect')
    s.win(((X(0.35),Y(0.05)),(X(0.35),Y(0.95))),0.75,1.1,0.40,3.40,'rect')
    s.win(((X(0.0),Y(0.95)),(X(0.0),Y(0.05))),0.25,1.1,0.40,3.40,'rect')
    s.win(((X(0.0),Y(0.95)),(X(0.0),Y(0.05))),0.75,1.1,0.40,3.40,'rect')
    s.win(((X(0.0),Y(0.05)),(X(0.35),Y(0.05))),0.125,1.1,4.00,5.92,'arch')
    s.win(((X(0.0),Y(0.05)),(X(0.35),Y(0.05))),0.375,1.1,4.00,5.92,'arch')
    s.win(((X(0.0),Y(0.05)),(X(0.35),Y(0.05))),0.625,1.1,4.00,5.92,'arch')
    s.win(((X(0.0),Y(0.05)),(X(0.35),Y(0.05))),0.875,1.1,4.00,5.92,'arch')
    s.win(((X(0.35),Y(0.95)),(X(0.0),Y(0.95))),0.125,1.1,4.00,5.92,'arch')
    s.win(((X(0.35),Y(0.95)),(X(0.0),Y(0.95))),0.375,1.1,4.00,5.92,'arch')
    s.win(((X(0.35),Y(0.95)),(X(0.0),Y(0.95))),0.625,1.1,4.00,5.92,'arch')
    s.win(((X(0.35),Y(0.95)),(X(0.0),Y(0.95))),0.875,1.1,4.00,5.92,'arch')
    s.win(((X(0.35),Y(0.05)),(X(0.35),Y(0.95))),0.25,1.1,4.00,5.92,'arch')
    s.win(((X(0.35),Y(0.05)),(X(0.35),Y(0.95))),0.75,1.1,4.00,5.92,'arch')
    s.win(((X(0.0),Y(0.95)),(X(0.0),Y(0.05))),0.25,1.1,4.00,5.92,'arch')
    s.win(((X(0.0),Y(0.95)),(X(0.0),Y(0.05))),0.75,1.1,4.00,5.92,'arch')
    s.win(((X(0.0),Y(0.05)),(X(0.35),Y(0.05))),0.125,1.1,7.10,9.02,'arch')
    s.win(((X(0.0),Y(0.05)),(X(0.35),Y(0.05))),0.375,1.1,7.10,9.02,'arch')
    s.win(((X(0.0),Y(0.05)),(X(0.35),Y(0.05))),0.625,1.1,7.10,9.02,'arch')
    s.win(((X(0.0),Y(0.05)),(X(0.35),Y(0.05))),0.875,1.1,7.10,9.02,'arch')
    s.win(((X(0.35),Y(0.95)),(X(0.0),Y(0.95))),0.125,1.1,7.10,9.02,'arch')
    s.win(((X(0.35),Y(0.95)),(X(0.0),Y(0.95))),0.375,1.1,7.10,9.02,'arch')
    s.win(((X(0.35),Y(0.95)),(X(0.0),Y(0.95))),0.625,1.1,7.10,9.02,'arch')
    s.win(((X(0.35),Y(0.95)),(X(0.0),Y(0.95))),0.875,1.1,7.10,9.02,'arch')
    s.win(((X(0.35),Y(0.05)),(X(0.35),Y(0.95))),0.25,1.1,7.10,9.02,'arch')
    s.win(((X(0.35),Y(0.05)),(X(0.35),Y(0.95))),0.75,1.1,7.10,9.02,'arch')
    s.win(((X(0.0),Y(0.95)),(X(0.0),Y(0.05))),0.25,1.1,7.10,9.02,'arch')
    s.win(((X(0.0),Y(0.95)),(X(0.0),Y(0.05))),0.75,1.1,7.10,9.02,'arch')
    s.win(((X(0.0),Y(0.05)),(X(0.35),Y(0.05))),0.5,1.7,0.12,3.20,'door')
def finish(s):
    s.band(X(0.0),X(0.35),Y(0.05),Y(0.95),0,0.8,mat='trim',off=0.06)
    s.band(X(0.0),X(0.35),Y(0.05),Y(0.95),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    pass
    s.steps(((X(0.0),Y(0.05)),(X(0.35),Y(0.05))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): 3-bay arched Italianate S front with storefront/awning/sign band, 4-bay arched W side and bracketed cornice (merged strip still flagged).

    # 3-bay arched Italianate front (S) + 4-bay side (W), storefront, cornice
    for t in (0.20,0.50,0.80):
        s.win(((X(0.0),Y(0.05)-0.20),(X(0.35),Y(0.05)-0.20)),t,2.7,0.35,3.35,'rect')
        for h in (4.25,7.35): s.win(((X(0.0),Y(0.05)-0.20),(X(0.35),Y(0.05)-0.20)),t,1.7,h,h+2.25,'arch')
    s.box(X(0.015),X(0.335),Y(0.05)-1.35,Y(0.05)-0.1,3.55,3.78,mat='roof')
    s.seg((X(0.0),Y(0.05)-0.24),(X(0.35),Y(0.05)-0.24),3.9,4.4,'accent')
    for t in (0.18,0.40,0.62,0.84):
        for h in (4.25,7.35): s.win(((X(0.0)-0.20,Y(0.05)),(X(0.0)-0.20,Y(0.95))),t,1.6,h,h+2.25,'arch')
    s.band(X(0.0),X(0.35),Y(0.05),Y(0.95),EAVE-0.15,EAVE+0.55,mat='trim',off=0.24)
    s.brackets(((X(0.0),Y(0.05)-0.28),(X(0.35),Y(0.05)-0.28)),EAVE-0.8,n=10)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.5m, total 11.3m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
