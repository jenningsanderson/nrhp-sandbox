#!/usr/bin/env python3
"""Grand Forks Mercantile Building 1898 (04000700), 112-118 N. Third St., Grand Forks.
Evidence read/viewed 2026-12-30: 1898 Grand Forks Mercantile Co. Building, 125ft front x 100ft deep, 3-story brick, flat roof, classical base/shaft/capital with corbelled cornice, retail/warehouse; nomination photos viewed (long many-bay west front on N. 3rd St.).
Match: reassigned/merged: no candidate near erroneous NRHP point; 1598.7m2 footprint at 124 N. 3rd St. (82001327) is the merged Mercantile block, eastern/larger strip interpreted; shared GERS grouped. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (-39.48 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='04000700'; NAME='Grand Forks Mercantile Building 1898'; GERS='759db213-3c3c-4516-b1fb-1b8ede212560'
ANG=-39.48; EAVE=10.5; TOTAL=11.3
WALL=[0.55, 0.38, 0.3, 1]; ROOF=[0.3, 0.3, 0.3, 1]; ACCENT=[0.85, 0.8, 0.7, 1]; TEXTURE='brick'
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
    s.walls(X(0.3),X(1.0),Y(0.05),Y(0.95),0,EAVE)
    s.prism([(X(0.3),Y(0.05)),(X(1.0),Y(0.05)),(X(1.0),Y(0.95)),(X(0.3),Y(0.95))],EAVE,EAVE+0.35,mat='roof',cap='roof')
def identity(s):
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.056,1.1,0.40,3.40,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.167,1.1,0.40,3.40,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.278,1.1,0.40,3.40,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.389,1.1,0.40,3.40,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.5,1.1,0.40,3.40,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.611,1.1,0.40,3.40,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.722,1.1,0.40,3.40,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.833,1.1,0.40,3.40,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.944,1.1,0.40,3.40,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.056,1.1,0.40,3.40,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.167,1.1,0.40,3.40,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.278,1.1,0.40,3.40,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.389,1.1,0.40,3.40,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.5,1.1,0.40,3.40,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.611,1.1,0.40,3.40,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.722,1.1,0.40,3.40,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.833,1.1,0.40,3.40,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.944,1.1,0.40,3.40,'rect')
    s.win(((X(1.0),Y(0.05)),(X(1.0),Y(0.95))),0.125,1.1,0.40,3.40,'rect')
    s.win(((X(1.0),Y(0.05)),(X(1.0),Y(0.95))),0.375,1.1,0.40,3.40,'rect')
    s.win(((X(1.0),Y(0.05)),(X(1.0),Y(0.95))),0.625,1.1,0.40,3.40,'rect')
    s.win(((X(1.0),Y(0.05)),(X(1.0),Y(0.95))),0.875,1.1,0.40,3.40,'rect')
    s.win(((X(0.3),Y(0.95)),(X(0.3),Y(0.05))),0.125,1.1,0.40,3.40,'rect')
    s.win(((X(0.3),Y(0.95)),(X(0.3),Y(0.05))),0.375,1.1,0.40,3.40,'rect')
    s.win(((X(0.3),Y(0.95)),(X(0.3),Y(0.05))),0.625,1.1,0.40,3.40,'rect')
    s.win(((X(0.3),Y(0.95)),(X(0.3),Y(0.05))),0.875,1.1,0.40,3.40,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.056,1.1,4.00,5.92,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.167,1.1,4.00,5.92,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.278,1.1,4.00,5.92,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.389,1.1,4.00,5.92,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.5,1.1,4.00,5.92,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.611,1.1,4.00,5.92,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.722,1.1,4.00,5.92,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.833,1.1,4.00,5.92,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.944,1.1,4.00,5.92,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.056,1.1,4.00,5.92,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.167,1.1,4.00,5.92,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.278,1.1,4.00,5.92,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.389,1.1,4.00,5.92,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.5,1.1,4.00,5.92,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.611,1.1,4.00,5.92,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.722,1.1,4.00,5.92,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.833,1.1,4.00,5.92,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.944,1.1,4.00,5.92,'rect')
    s.win(((X(1.0),Y(0.05)),(X(1.0),Y(0.95))),0.125,1.1,4.00,5.92,'rect')
    s.win(((X(1.0),Y(0.05)),(X(1.0),Y(0.95))),0.375,1.1,4.00,5.92,'rect')
    s.win(((X(1.0),Y(0.05)),(X(1.0),Y(0.95))),0.625,1.1,4.00,5.92,'rect')
    s.win(((X(1.0),Y(0.05)),(X(1.0),Y(0.95))),0.875,1.1,4.00,5.92,'rect')
    s.win(((X(0.3),Y(0.95)),(X(0.3),Y(0.05))),0.125,1.1,4.00,5.92,'rect')
    s.win(((X(0.3),Y(0.95)),(X(0.3),Y(0.05))),0.375,1.1,4.00,5.92,'rect')
    s.win(((X(0.3),Y(0.95)),(X(0.3),Y(0.05))),0.625,1.1,4.00,5.92,'rect')
    s.win(((X(0.3),Y(0.95)),(X(0.3),Y(0.05))),0.875,1.1,4.00,5.92,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.056,1.1,7.10,9.02,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.167,1.1,7.10,9.02,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.278,1.1,7.10,9.02,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.389,1.1,7.10,9.02,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.5,1.1,7.10,9.02,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.611,1.1,7.10,9.02,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.722,1.1,7.10,9.02,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.833,1.1,7.10,9.02,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.944,1.1,7.10,9.02,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.056,1.1,7.10,9.02,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.167,1.1,7.10,9.02,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.278,1.1,7.10,9.02,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.389,1.1,7.10,9.02,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.5,1.1,7.10,9.02,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.611,1.1,7.10,9.02,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.722,1.1,7.10,9.02,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.833,1.1,7.10,9.02,'rect')
    s.win(((X(1.0),Y(0.95)),(X(0.3),Y(0.95))),0.944,1.1,7.10,9.02,'rect')
    s.win(((X(1.0),Y(0.05)),(X(1.0),Y(0.95))),0.125,1.1,7.10,9.02,'rect')
    s.win(((X(1.0),Y(0.05)),(X(1.0),Y(0.95))),0.375,1.1,7.10,9.02,'rect')
    s.win(((X(1.0),Y(0.05)),(X(1.0),Y(0.95))),0.625,1.1,7.10,9.02,'rect')
    s.win(((X(1.0),Y(0.05)),(X(1.0),Y(0.95))),0.875,1.1,7.10,9.02,'rect')
    s.win(((X(0.3),Y(0.95)),(X(0.3),Y(0.05))),0.125,1.1,7.10,9.02,'rect')
    s.win(((X(0.3),Y(0.95)),(X(0.3),Y(0.05))),0.375,1.1,7.10,9.02,'rect')
    s.win(((X(0.3),Y(0.95)),(X(0.3),Y(0.05))),0.625,1.1,7.10,9.02,'rect')
    s.win(((X(0.3),Y(0.95)),(X(0.3),Y(0.05))),0.875,1.1,7.10,9.02,'rect')
    s.win(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.5,1.7,0.12,3.20,'door')
def finish(s):
    s.band(X(0.3),X(1.0),Y(0.05),Y(0.95),0,0.8,mat='trim',off=0.06)
    s.band(X(0.3),X(1.0),Y(0.05),Y(0.95),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    pass
    s.steps(((X(0.3),Y(0.05)),(X(1.0),Y(0.05))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): 9-bay S Mercantile front with pilasters, storefront glazing, awning, sign band, regular upper sash and corbelled cornice (merged-footprint identity unchanged, still flagged).

    # many-bay Mercantile front (S long edge): pilasters, storefront, awning, corbels
    for i in range(10): s.box(X(0.30+0.07*i)-0.28,X(0.30+0.07*i)+0.28,Y(0.05)-0.30,Y(0.05),0,EAVE,mat='trim')
    for i in range(9):
        t=(i+0.5)/9; s.win(((X(0.30),Y(0.05)-0.18),(X(1.0),Y(0.05)-0.18)),t,2.7,0.35,3.35,'rect')
        for h in (4.15,7.25): s.win(((X(0.30),Y(0.05)-0.18),(X(1.0),Y(0.05)-0.18)),t,1.5,h,h+2.15,'rect')
    s.box(X(0.315),X(0.985),Y(0.05)-1.35,Y(0.05)-0.1,3.55,3.78,mat='roof')
    s.seg((X(0.30),Y(0.05)-0.22),(X(1.0),Y(0.05)-0.22),3.85,4.35,'accent')
    s.band(X(0.30),X(1.0),Y(0.05),Y(0.95),EAVE-0.15,EAVE+0.55,mat='trim',off=0.22)
    s.brackets(((X(0.30),Y(0.05)-0.25),(X(1.0),Y(0.05)-0.25)),EAVE-0.75,n=18)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 10.5m, total 11.3m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
