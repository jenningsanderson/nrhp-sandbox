#!/usr/bin/env python3
"""Linwell, Martin V., House (80002914), 316 S. Raymond St., Northwood.
Evidence read/viewed 2026-12-30: Martin V. Linwell House, late Queen Anne 3-story wood frame, square plan, fieldstone foundation, octagonal corner turret with bellcast shingled roof, semicircular bay tower, wide 1-story porch with Tuscan columns, steep gables, varied siding; text + photos viewed.
Match: assumptive: 168.1m2 at 8.3m in Northwood; no rival house of scale. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u along principal footprint edge (89.56 deg), v across; X(f)/Y(f) map 0..1 across footprint extents in that frame.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-m); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='80002914'; NAME='Linwell, Martin V., House'; GERS='b6f3eeaa-e0fe-4855-8692-dcad036164f8'
ANG=89.56; EAVE=8.0; TOTAL=12.2
WALL=[0.88, 0.85, 0.78, 1]; ROOF=[0.35, 0.32, 0.3, 1]; ACCENT=[0.7, 0.6, 0.48, 1]; TEXTURE='wood'
ANCHOR=(-97.5685658000,47.7324167500)
FOOTPRINTS=[{"gersId": 'b6f3eeaa-e0fe-4855-8692-dcad036164f8', "version": 1, "outline": [[-97.5685869, 47.7324807], [-97.5686648, 47.7324812], [-97.5686664, 47.7323404], [-97.5684834, 47.7323394], [-97.5684828, 47.7323942], [-97.5685278, 47.7323944], [-97.5685271, 47.7324517], [-97.5685872, 47.732452], [-97.5685869, 47.7324807]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000c71b4fba636458c0c1b975edc1dd4740ba980b01656458c0a977a7f1c1dd47406195c107656458c010c58954bddd474069d43208626458c04049264cbddd4740aa95ae05626458c0da63d817bfdd47407af76cc2626458c003e38519bfdd4740f1587dbf626458c026b330fac0dd4740263b91bb636458c0e5f1b4fcc0dd4740c71b4fba636458c0c1b975edc1dd4740',-97.5685658000,47.7324167500)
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
    s.roof_gable(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE,TOTAL,axis='u')
def identity(s):
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.125,1.1,0.90,2.31,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.375,1.1,0.90,2.31,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.875,1.1,0.90,2.31,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.125,1.1,0.90,2.31,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.375,1.1,0.90,2.31,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.625,1.1,0.90,2.31,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.875,1.1,0.90,2.31,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,0.90,2.31,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,0.90,2.31,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,0.90,2.31,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,0.90,2.31,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.125,1.1,3.17,4.57,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.375,1.1,3.17,4.57,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.625,1.1,3.17,4.57,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.875,1.1,3.17,4.57,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.125,1.1,3.17,4.57,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.375,1.1,3.17,4.57,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.625,1.1,3.17,4.57,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.875,1.1,3.17,4.57,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,3.17,4.57,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,3.17,4.57,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,3.17,4.57,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,3.17,4.57,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.125,1.1,5.43,6.84,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.375,1.1,5.43,6.84,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.625,1.1,5.43,6.84,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.875,1.1,5.43,6.84,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.125,1.1,5.43,6.84,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.375,1.1,5.43,6.84,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.625,1.1,5.43,6.84,'rect')
    s.win(((X(0.96),Y(0.96)),(X(0.04),Y(0.96))),0.875,1.1,5.43,6.84,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.25,1.1,5.43,6.84,'rect')
    s.win(((X(0.96),Y(0.04)),(X(0.96),Y(0.96))),0.75,1.1,5.43,6.84,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.25,1.1,5.43,6.84,'rect')
    s.win(((X(0.04),Y(0.96)),(X(0.04),Y(0.04))),0.75,1.1,5.43,6.84,'rect')
    s.win(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,1.7,0.12,3.20,'door')
def finish(s):
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),0,0.8,mat='trim',off=0.06)
    s.band(X(0.04),X(0.96),Y(0.04),Y(0.96),EAVE-0.5,EAVE+0.05,mat='trim',off=0.10)
    s.cyl(X(0.94),Y(0.12),1.5,0,EAVE+1.2,mat='wall',seg=8); s.cone(X(0.94),Y(0.12),1.8,EAVE+1.2,TOTAL,mat='roof',seg=8)
    s.box(X(0.25),X(0.75),Y(0.04-0.12),Y(0.04),2.9,3.15,mat='roof')
    [s.column(X(x),Y(0.04-0.09),0,2.9,r=0.12) for x in (0.28,0.42,0.58,0.72)]
    s.dormer(X(0.35),Y(0.14),'S',EAVE-0.4,w=1.2,h=1.3)
    s.dormer(X(0.65),Y(0.14),'S',EAVE-0.4,w=1.2,h=1.3)
    s.chimney(X(0.8),Y(0.62),EAVE,TOTAL-0.3,0.7)
    s.steps(((X(0.04),Y(0.04)),(X(0.96),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-m largest discrepancy): enlarged octagonal turret with two-tier bellcast roof, semicircular bay with conical cap, wrap porch with Tuscan columns/rail and regular upper sash.

    # octagonal turret + bellcast roof, semicircular bay, wrap porch (S)
    s.cyl(X(0.94),Y(0.10),2.05,0,EAVE+0.9,mat='wall',seg=8)
    s.cone(X(0.94),Y(0.10),2.75,EAVE+0.9,EAVE+2.15,mat='roof',seg=8)
    s.cone(X(0.94),Y(0.10),1.85,EAVE+2.15,TOTAL+0.5,mat='roof',seg=8)
    s.cyl(X(0.07),Y(0.12),1.75,0,5.9,mat='wall',seg=14)
    s.cone(X(0.07),Y(0.12),2.05,5.9,7.3,mat='roof',seg=14)
    for cx in (0.07,0.94):
        for h in (1.25,4.25): s.win(((X(cx-0.10),Y(0.04)-1.15),(X(cx+0.10),Y(0.04)-1.15)),0.5,1.05,h,h+2.15,'rect')
    s.box(X(0.16),X(0.84),Y(0.04)-2.15,Y(0.04),3.15,3.42,mat='roof')
    for f in (0.20,0.34,0.66,0.80): s.column(X(f),Y(0.04)-1.95,0,3.15,r=0.15)
    s.rail(((X(0.18),Y(0.04)-1.95),(X(0.82),Y(0.04)-1.95)),0.15,1.0,n=15)
    for t in (0.30,0.50,0.70): s.win(((X(0.04),Y(0.04)-0.20),(X(0.96),Y(0.04)-0.20)),t,1.3,4.35,6.75,'rect')
    for h in (3.75,6.95): s.seg((X(0.05),Y(0.04)-0.22),(X(0.95),Y(0.04)-0.22),h,h+0.30,'accent')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.0m, total 12.2m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
