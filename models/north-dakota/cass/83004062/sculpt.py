#!/usr/bin/env python3
"""Cass County Courthouse (83004062), 211 S. 9th St., Fargo.
Evidence read/viewed 2026-12-30: 1904-06 courthouse: 3 stories incl raised basement, Port Wing brown sandstone, rusticated foundation, belt courses, Renaissance Revival, modified hipped roof, projecting corner towers, central French Second Empire clock tower, pedimented entrance with Ionic granite columns and Palladian arch; photo viewed.
Match: certain: point-in named Cass County Courthouse footprint, score 115. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-l); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='83004062'; NAME='Cass County Courthouse'; GERS='6fd5e1ee-3aac-45ca-8f95-03c03b7e08d8'
ANG=0; EAVE=13.0; TOTAL=25.0
WALL=[0.48, 0.34, 0.26, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.78, 0.7, 0.6, 1]; TEXTURE='stone'
ANCHOR=(-96.7934426,46.87207694)
FOOTPRINTS=[{"gersId": '6fd5e1ee-3aac-45ca-8f95-03c03b7e08d8', "version": 1, "outline": [[-96.7932628, 46.8722232], [-96.7935291, 46.8722392], [-96.7935536, 46.8720485], [-96.7935669, 46.8719449], [-96.7933006, 46.8719289], [-96.7932628, 46.8722232]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000600000089c855d1c43258c0ff678302a56f4740283b472ec93258c00525bb88a56f4740e0e70995c93258c04f0306499f6f47400aacd2ccc93258c0feb4f6e39b6f47406b39e16fc53258c0f8f7be5d9b6f474089c855d1c43258c0ff678302a56f4740',-96.7934426,46.87207694)
T,_th=uv_transform(ANG)
UV=PTS
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.08),X(0.92),Y(0.05),Y(0.95),0,EAVE)
    s.roof_hip(X(0.08),X(0.92),Y(0.05),Y(0.95),EAVE,16.2,min(WD,DP)*0.28)
    s.walls(X(0.34),X(0.72),Y(0.34),Y(0.66),0,19.0); s.pyramid(X(0.53),Y(0.5),WD*0.21,DP*0.18,19.0,23.4); s.cyl(X(0.53),Y(0.5),1.0,23.4,24.25,mat='accent',seg=8); s.cone(X(0.53),Y(0.5),1.3,24.25,TOTAL,mat='roof',seg=8)
def identity(s):
    s.win(((X(0.08),Y(0.05)),(X(0.92),Y(0.05))),0.100,1.1,0.8,3.2,'arch')
    s.win(((X(0.08),Y(0.05)),(X(0.92),Y(0.05))),0.300,1.1,0.8,3.2,'arch')
    s.win(((X(0.08),Y(0.05)),(X(0.92),Y(0.05))),0.500,1.1,0.8,3.2,'arch')
    s.win(((X(0.08),Y(0.05)),(X(0.92),Y(0.05))),0.700,1.1,0.8,3.2,'arch')
    s.win(((X(0.08),Y(0.05)),(X(0.92),Y(0.05))),0.900,1.1,0.8,3.2,'arch')
    s.win(((X(0.08),Y(0.05)),(X(0.92),Y(0.05))),0.100,1.2,4.2,7.2,'rect')
    s.win(((X(0.08),Y(0.05)),(X(0.92),Y(0.05))),0.300,1.2,4.2,7.2,'rect')
    s.win(((X(0.08),Y(0.05)),(X(0.92),Y(0.05))),0.500,1.2,4.2,7.2,'rect')
    s.win(((X(0.08),Y(0.05)),(X(0.92),Y(0.05))),0.700,1.2,4.2,7.2,'rect')
    s.win(((X(0.08),Y(0.05)),(X(0.92),Y(0.05))),0.900,1.2,4.2,7.2,'rect')
    s.win(((X(0.08),Y(0.05)),(X(0.92),Y(0.05))),0.100,1.2,8.4,11.6,'arch')
    s.win(((X(0.08),Y(0.05)),(X(0.92),Y(0.05))),0.300,1.2,8.4,11.6,'arch')
    s.win(((X(0.08),Y(0.05)),(X(0.92),Y(0.05))),0.500,1.2,8.4,11.6,'arch')
    s.win(((X(0.08),Y(0.05)),(X(0.92),Y(0.05))),0.700,1.2,8.4,11.6,'arch')
    s.win(((X(0.08),Y(0.05)),(X(0.92),Y(0.05))),0.900,1.2,8.4,11.6,'arch')
    s.win(((X(0.92),Y(0.95)),(X(0.08),Y(0.95))),0.100,1.1,0.8,3.2,'arch')
    s.win(((X(0.92),Y(0.95)),(X(0.08),Y(0.95))),0.300,1.1,0.8,3.2,'arch')
    s.win(((X(0.92),Y(0.95)),(X(0.08),Y(0.95))),0.500,1.1,0.8,3.2,'arch')
    s.win(((X(0.92),Y(0.95)),(X(0.08),Y(0.95))),0.700,1.1,0.8,3.2,'arch')
    s.win(((X(0.92),Y(0.95)),(X(0.08),Y(0.95))),0.900,1.1,0.8,3.2,'arch')
    s.win(((X(0.92),Y(0.95)),(X(0.08),Y(0.95))),0.100,1.2,4.2,7.2,'rect')
    s.win(((X(0.92),Y(0.95)),(X(0.08),Y(0.95))),0.300,1.2,4.2,7.2,'rect')
    s.win(((X(0.92),Y(0.95)),(X(0.08),Y(0.95))),0.500,1.2,4.2,7.2,'rect')
    s.win(((X(0.92),Y(0.95)),(X(0.08),Y(0.95))),0.700,1.2,4.2,7.2,'rect')
    s.win(((X(0.92),Y(0.95)),(X(0.08),Y(0.95))),0.900,1.2,4.2,7.2,'rect')
    s.win(((X(0.92),Y(0.95)),(X(0.08),Y(0.95))),0.100,1.2,8.4,11.6,'arch')
    s.win(((X(0.92),Y(0.95)),(X(0.08),Y(0.95))),0.300,1.2,8.4,11.6,'arch')
    s.win(((X(0.92),Y(0.95)),(X(0.08),Y(0.95))),0.500,1.2,8.4,11.6,'arch')
    s.win(((X(0.92),Y(0.95)),(X(0.08),Y(0.95))),0.700,1.2,8.4,11.6,'arch')
    s.win(((X(0.92),Y(0.95)),(X(0.08),Y(0.95))),0.900,1.2,8.4,11.6,'arch')
    s.win(((X(0.92),Y(0.05)),(X(0.92),Y(0.95))),0.071,1.1,0.8,3.2,'arch')
    s.win(((X(0.92),Y(0.05)),(X(0.92),Y(0.95))),0.214,1.1,0.8,3.2,'arch')
    s.win(((X(0.92),Y(0.05)),(X(0.92),Y(0.95))),0.357,1.1,0.8,3.2,'arch')
    s.win(((X(0.92),Y(0.05)),(X(0.92),Y(0.95))),0.643,1.1,0.8,3.2,'arch')
    s.win(((X(0.92),Y(0.05)),(X(0.92),Y(0.95))),0.786,1.1,0.8,3.2,'arch')
    s.win(((X(0.92),Y(0.05)),(X(0.92),Y(0.95))),0.929,1.1,0.8,3.2,'arch')
    s.win(((X(0.92),Y(0.05)),(X(0.92),Y(0.95))),0.071,1.2,4.2,7.2,'rect')
    s.win(((X(0.92),Y(0.05)),(X(0.92),Y(0.95))),0.214,1.2,4.2,7.2,'rect')
    s.win(((X(0.92),Y(0.05)),(X(0.92),Y(0.95))),0.357,1.2,4.2,7.2,'rect')
    s.win(((X(0.92),Y(0.05)),(X(0.92),Y(0.95))),0.500,1.2,4.2,7.2,'rect')
    s.win(((X(0.92),Y(0.05)),(X(0.92),Y(0.95))),0.643,1.2,4.2,7.2,'rect')
    s.win(((X(0.92),Y(0.05)),(X(0.92),Y(0.95))),0.786,1.2,4.2,7.2,'rect')
    s.win(((X(0.92),Y(0.05)),(X(0.92),Y(0.95))),0.929,1.2,4.2,7.2,'rect')
    s.win(((X(0.92),Y(0.05)),(X(0.92),Y(0.95))),0.071,1.2,8.4,11.6,'arch')
    s.win(((X(0.92),Y(0.05)),(X(0.92),Y(0.95))),0.214,1.2,8.4,11.6,'arch')
    s.win(((X(0.92),Y(0.05)),(X(0.92),Y(0.95))),0.357,1.2,8.4,11.6,'arch')
    s.win(((X(0.92),Y(0.05)),(X(0.92),Y(0.95))),0.500,1.2,8.4,11.6,'arch')
    s.win(((X(0.92),Y(0.05)),(X(0.92),Y(0.95))),0.643,1.2,8.4,11.6,'arch')
    s.win(((X(0.92),Y(0.05)),(X(0.92),Y(0.95))),0.786,1.2,8.4,11.6,'arch')
    s.win(((X(0.92),Y(0.05)),(X(0.92),Y(0.95))),0.929,1.2,8.4,11.6,'arch')
    s.win(((X(0.08),Y(0.95)),(X(0.08),Y(0.05))),0.071,1.1,0.8,3.2,'arch')
    s.win(((X(0.08),Y(0.95)),(X(0.08),Y(0.05))),0.214,1.1,0.8,3.2,'arch')
    s.win(((X(0.08),Y(0.95)),(X(0.08),Y(0.05))),0.357,1.1,0.8,3.2,'arch')
    s.win(((X(0.08),Y(0.95)),(X(0.08),Y(0.05))),0.500,1.1,0.8,3.2,'arch')
    s.win(((X(0.08),Y(0.95)),(X(0.08),Y(0.05))),0.643,1.1,0.8,3.2,'arch')
    s.win(((X(0.08),Y(0.95)),(X(0.08),Y(0.05))),0.786,1.1,0.8,3.2,'arch')
    s.win(((X(0.08),Y(0.95)),(X(0.08),Y(0.05))),0.929,1.1,0.8,3.2,'arch')
    s.win(((X(0.08),Y(0.95)),(X(0.08),Y(0.05))),0.071,1.2,4.2,7.2,'rect')
    s.win(((X(0.08),Y(0.95)),(X(0.08),Y(0.05))),0.214,1.2,4.2,7.2,'rect')
    s.win(((X(0.08),Y(0.95)),(X(0.08),Y(0.05))),0.357,1.2,4.2,7.2,'rect')
    s.win(((X(0.08),Y(0.95)),(X(0.08),Y(0.05))),0.500,1.2,4.2,7.2,'rect')
    s.win(((X(0.08),Y(0.95)),(X(0.08),Y(0.05))),0.643,1.2,4.2,7.2,'rect')
    s.win(((X(0.08),Y(0.95)),(X(0.08),Y(0.05))),0.786,1.2,4.2,7.2,'rect')
    s.win(((X(0.08),Y(0.95)),(X(0.08),Y(0.05))),0.929,1.2,4.2,7.2,'rect')
    s.win(((X(0.08),Y(0.95)),(X(0.08),Y(0.05))),0.071,1.2,8.4,11.6,'arch')
    s.win(((X(0.08),Y(0.95)),(X(0.08),Y(0.05))),0.214,1.2,8.4,11.6,'arch')
    s.win(((X(0.08),Y(0.95)),(X(0.08),Y(0.05))),0.357,1.2,8.4,11.6,'arch')
    s.win(((X(0.08),Y(0.95)),(X(0.08),Y(0.05))),0.500,1.2,8.4,11.6,'arch')
    s.win(((X(0.08),Y(0.95)),(X(0.08),Y(0.05))),0.643,1.2,8.4,11.6,'arch')
    s.win(((X(0.08),Y(0.95)),(X(0.08),Y(0.05))),0.786,1.2,8.4,11.6,'arch')
    s.win(((X(0.08),Y(0.95)),(X(0.08),Y(0.05))),0.929,1.2,8.4,11.6,'arch')
    s.win(((X(0.92),Y(0.05)),(X(0.92),Y(0.95))),0.5,1.7,0.12,3.4,'door')
def finish(s):
    s.band(X(0.08),X(0.92),Y(0.05),Y(0.95),0,0.9,mat='trim',off=0.06)
    s.band(X(0.08),X(0.92),Y(0.05),Y(0.95),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.win(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.5,2.2,0.4,4.6,'arch'); [s.column(X(0.97),Y(f),0,5.2,0.24) for f in (0.40,0.46,0.54,0.60)]; s.pyramid(X(0.88),Y(0.5),WD*0.09,DP*0.16,12.8,15.2); s.steps(((X(0.95),Y(0.05)),(X(0.95),Y(0.95))),0.5,w=4.0,top=0.9,n=4)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-l largest discrepancy): enlarged central clock tower with four clock discs, projecting corner towers with conical caps, pedimented Ionic entry with capitals/entablature, and belt courses.
    # clock faces on enlarged tower, projecting corner towers, pedimented Ionic entry, belt courses
    s.win(((X(0.72),Y(0.34)),(X(0.72),Y(0.66))),0.5,2.0,16.2,18.6,'disc')
    s.win(((X(0.34),Y(0.66)),(X(0.34),Y(0.34))),0.5,2.0,16.2,18.6,'disc')
    s.win(((X(0.34),Y(0.34)),(X(0.72),Y(0.34))),0.5,2.0,16.2,18.6,'disc')
    s.win(((X(0.72),Y(0.66)),(X(0.34),Y(0.66))),0.5,2.0,16.2,18.6,'disc')
    for fx in (0.08,0.92):
        for fy in (0.05,0.95):
            s.cyl(X(fx),Y(fy),1.65,0,14.6,mat='wall',seg=10); s.cone(X(fx),Y(fy),1.95,14.6,16.8,mat='roof',seg=10)
    s.box(X(0.92),X(1.0),Y(0.36),Y(0.64),5.15,5.65,mat='trim')
    s.pyramid(X(0.96),Y(0.5),WD*0.05,DP*0.16,5.65,6.9,mat='trim')
    for f in (0.40,0.46,0.54,0.60): s.box(X(0.95),X(0.99),Y(f)-0.22,Y(f)+0.22,5.0,5.35,mat='accent')
    s.band(X(0.08),X(0.92),Y(0.05),Y(0.95),4.5,4.95,mat='trim',off=0.09); s.band(X(0.08),X(0.92),Y(0.05),Y(0.95),8.6,9.05,mat='trim',off=0.09)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 13.0m, total 25.0m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
