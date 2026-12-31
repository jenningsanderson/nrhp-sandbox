#!/usr/bin/env python3
"""St. Michael's Parochial School (16000457), 504 5th Ave., N., Grand Forks.
Evidence read/viewed 2026-12-30: St. Michael's Parochial School complex: 1916 Romanesque/Colonial Revival brick school (2 stories + raised basement + attic, hipped shingle roof, hipped dormers, Colonial cupola with cross, round-arch entry) attached to 1949 Youth Center and 1953 modernist addition, all brick; Section 7 read, Photos placeholder.
Match: held: 1097.2m2 complex footprint at 35.3m, only school-scale candidate. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (-34.67 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='16000457'; NAME="St. Michael's Parochial School"; GERS='eb7a6509-aee2-453d-8fba-cd1727118212'
ANG=-34.67; EAVE=7.0; TOTAL=11.0
WALL=[0.55, 0.34, 0.27, 1]; ROOF=[0.35, 0.33, 0.32, 1]; ACCENT=[0.85, 0.8, 0.72, 1]; TEXTURE='brick'
ANCHOR=(-97.0396992621,47.9267776414)
FOOTPRINTS=[{"gersId": 'eb7a6509-aee2-453d-8fba-cd1727118212', "version": 4, "outline": [[-97.0394362, 47.9266719], [-97.0393952, 47.9266701], [-97.0393556, 47.926708], [-97.0395671, 47.9268073], [-97.0395205, 47.9268519], [-97.0395947, 47.9268867], [-97.0395915, 47.9269186], [-97.0396573, 47.9269494], [-97.0397089, 47.9269], [-97.0397662, 47.9269269], [-97.0397814, 47.9269276], [-97.0398407, 47.9269554], [-97.0398734, 47.9269569], [-97.039887, 47.9269438], [-97.0399511, 47.9269467], [-97.0399834, 47.9269158], [-97.0399899, 47.9268507], [-97.0400103, 47.9268516], [-97.0400594, 47.9268046], [-97.0399514, 47.9267539], [-97.0399325, 47.926772], [-97.039595, 47.9266136], [-97.0395926, 47.9266135], [-97.0395975, 47.9265645], [-97.0395695, 47.9265514], [-97.0395227, 47.9265493], [-97.0395236, 47.9265395], [-97.0395147, 47.926548], [-97.0395093, 47.926602], [-97.0394362, 47.9266719]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000001e000000d351691f864258c0a44f502f9df64740a4e77173854258c02dd736209df6474086ba59cd844258c08578245e9ef64740d81f7244884258c0d798219fa1f6474061c1fd80874258c0245e4315a3f64740136635b8884258c076cc2f39a4f64740c66cc9aa884258c0ed86c844a5f647400da3c5be894258c0fe052747a6f647400cb732978a4258c0ca54c1a8a4f647401e1f88878b4258c02ea4688aa5f647404dff48c78b4258c040e14790a5f647402fe301c08c4258c0e0ec7b79a6f64740be3e29498d4258c099261186a6f64740462234828d4258c06f1d2d18a6f647401cfc0e8f8e4258c04cd18030a6f6474081d888168f4258c0a6924b2da5f64740e62acc318f4258c02a63320ba3f6474034805c878f4258c0651fbf12a3f647406f394d55904258c024647b88a1f647407c1b51908e4258c061f82ddf9ff647400b630b418e4258c09c6c0377a0f64740738577b9884258c0b10342469bf64740798a66af884258c01c446b459bf6474037e0f3c3884258c03a9160aa99f64740d21a834e884258c011887c3c99f64740c7fc378a874258c0dbd0de2a99f64740e45afe8d874258c0e179a9d898f64740850daa68874258c04c16f71f99f64740d3d80352874258c04034f3e49af64740d351691f864258c0a44f502f9df64740',-97.0396992621,47.9267776414)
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
    s.roof_hip(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE,TOTAL,min(WD,DP)*0.26)
def identity(s):
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.062,1.1,0.90,2.70,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.188,1.1,0.90,2.70,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.312,1.1,0.90,2.70,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.438,1.1,0.90,2.70,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.688,1.1,0.90,2.70,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.812,1.1,0.90,2.70,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.938,1.1,0.90,2.70,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.062,1.1,0.90,2.70,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.188,1.1,0.90,2.70,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.312,1.1,0.90,2.70,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.438,1.1,0.90,2.70,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.562,1.1,0.90,2.70,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.688,1.1,0.90,2.70,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.812,1.1,0.90,2.70,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.938,1.1,0.90,2.70,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.125,1.1,0.90,2.70,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.375,1.1,0.90,2.70,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.625,1.1,0.90,2.70,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.875,1.1,0.90,2.70,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.125,1.1,0.90,2.70,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.375,1.1,0.90,2.70,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.625,1.1,0.90,2.70,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.875,1.1,0.90,2.70,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.062,1.1,3.80,5.60,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.188,1.1,3.80,5.60,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.312,1.1,3.80,5.60,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.438,1.1,3.80,5.60,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.562,1.1,3.80,5.60,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.688,1.1,3.80,5.60,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.812,1.1,3.80,5.60,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.938,1.1,3.80,5.60,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.062,1.1,3.80,5.60,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.188,1.1,3.80,5.60,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.312,1.1,3.80,5.60,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.438,1.1,3.80,5.60,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.562,1.1,3.80,5.60,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.688,1.1,3.80,5.60,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.812,1.1,3.80,5.60,'arch')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.938,1.1,3.80,5.60,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.125,1.1,3.80,5.60,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.375,1.1,3.80,5.60,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.625,1.1,3.80,5.60,'arch')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.875,1.1,3.80,5.60,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.125,1.1,3.80,5.60,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.375,1.1,3.80,5.60,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.625,1.1,3.80,5.60,'arch')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.875,1.1,3.80,5.60,'arch')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.20,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    s.cyl(X(0.5),Y(0.5),1.0,TOTAL-2.6,TOTAL-0.9,mat='trim',seg=8); s.cone(X(0.5),Y(0.5),1.25,TOTAL-0.9,TOTAL,mat='roof',seg=8)
    s.dormer(X(0.35),Y(0.14),'S',EAVE-0.4,w=1.2,h=1.3)
    s.dormer(X(0.65),Y(0.14),'S',EAVE-0.4,w=1.2,h=1.3)
    s.steps(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): regular tall round-arch S sash, large round-arch entry with steps, wing-joint pilasters, three hipped dormers and enlarged Colonial cupola with cross.

    # round-arch entry, regular tall arch sash, wing joints, enlarged cupola+cross
    for t in (0.11,0.24,0.37,0.63,0.76,0.89):
        for h in (1.35,4.55): s.win(((X(0.04),Y(0.04)-0.20),(X(0.96),Y(0.04)-0.20)),t,1.45,h,h+2.45,'arch')
    s.win(((X(0.04),Y(0.04)-0.24),(X(0.96),Y(0.04)-0.24)),0.5,2.9,0.35,4.6,'arch')
    s.steps(((X(0.04),Y(0.04)-0.2),(X(0.96),Y(0.04)-0.2)),0.5,w=4.2,top=0.9,n=4)
    for f in (0.335,0.665): s.box(X(f)-0.30,X(f)+0.30,Y(0.04)-0.34,Y(0.04)-0.02,0,EAVE,mat='trim')
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),3.95,4.35,mat='trim',off=0.13)
    for f in (0.20,0.50,0.80): s.dormer(X(f),Y(0.13),'S',EAVE-0.55,w=1.7,h=1.7)
    s.cyl(X(0.5),Y(0.5),1.55,TOTAL-1.2,TOTAL+0.45,mat='trim',seg=8)
    s.cone(X(0.5),Y(0.5),1.9,TOTAL+0.45,TOTAL+1.65,mat='roof',seg=8)
    s.box(X(0.5)-0.09,X(0.5)+0.09,Y(0.5)-0.09,Y(0.5)+0.09,TOTAL+1.45,TOTAL+2.55,mat='trim')
    s.box(X(0.5)-0.42,X(0.5)+0.42,Y(0.5)-0.09,Y(0.5)+0.09,TOTAL+2.0,TOTAL+2.18,mat='trim')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m, total 11.0m from Section 7/photo proportions; Overture height 6.686380386352539.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
