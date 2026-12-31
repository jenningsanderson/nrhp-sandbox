#!/usr/bin/env python3
"""Holes, James, House (86003740), 1230 Fifth St. N, Fargo.
Evidence read/viewed 2026-12-30: 1879 James Holes House (Archives substitute): brick Italianate, two interlocking 2-story rectangles, one-story veranda across west and part south with square columns/scroll brackets, brick label lintels, wide bracketed eaves, low hipped roofs, two internal brick chimneys.
Match: held: NPS not digitized (National Archives nomination substitute); named footprint score 45.1. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-l); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='86003740'; NAME='Holes, James, House'; GERS='4e067bba-7dfb-47af-b2ce-078655f373eb'
ANG=0; EAVE=7.5; TOTAL=9.6
WALL=[0.56, 0.34, 0.28, 1]; ROOF=[0.38, 0.36, 0.34, 1]; ACCENT=[0.88, 0.84, 0.76, 1]; TEXTURE='brick'
ANCHOR=(-96.78668069,46.89148852)
FOOTPRINTS=[{"gersId": '4e067bba-7dfb-47af-b2ce-078655f373eb', "version": 2, "outline": [[-96.786647, 46.8915407], [-96.7866472, 46.8915763], [-96.7868094, 46.8915759], [-96.7868089, 46.8914618], [-96.7867418, 46.8914619], [-96.7867417, 46.8914399], [-96.7866593, 46.8914401], [-96.7866593, 46.8914237], [-96.7865459, 46.891424], [-96.7865464, 46.8915409], [-96.786647, 46.8915407]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b000000c79fa86c583258c0c7c672011e7247405c5f7f6d583258c0c031152c1f724740dd4bd0155b3258c06d33ba281f724740e96cb7135b3258c01051966b1b7247405b5947fa593258c0a5106d6c1b72474090f9dbf9593258c0bd6ce0b31a72474008a63fa0583258c0e6eb8db51a72474008a63fa0583258c08d30fb2b1a72474062539dc4563258c04c6f7f2e1a7247405732b6c6563258c0f14520031e724740c79fa86c583258c0c7c672011e724740',-96.78668069,46.89148852)
T,_th=uv_transform(ANG)
UV=PTS
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.14),X(0.94),Y(0.06),Y(0.94),0,EAVE)
    s.roof_hip(X(0.14),X(0.94),Y(0.06),Y(0.94),EAVE,TOTAL,min(WD,DP)*0.28)
    s.box(X(0.0),X(0.16),Y(0.05),Y(0.95),3.6,3.9,mat='roof')
def identity(s):
    s.win(((X(0.14),Y(0.06)),(X(0.94),Y(0.06))),0.100,1.1,0.9,3.5,'rect')
    s.win(((X(0.14),Y(0.06)),(X(0.94),Y(0.06))),0.300,1.1,0.9,3.5,'rect')
    s.win(((X(0.14),Y(0.06)),(X(0.94),Y(0.06))),0.500,1.1,0.9,3.5,'rect')
    s.win(((X(0.14),Y(0.06)),(X(0.94),Y(0.06))),0.700,1.1,0.9,3.5,'rect')
    s.win(((X(0.14),Y(0.06)),(X(0.94),Y(0.06))),0.900,1.1,0.9,3.5,'rect')
    s.win(((X(0.14),Y(0.06)),(X(0.94),Y(0.06))),0.100,1.1,4.3,6.8,'arch')
    s.win(((X(0.14),Y(0.06)),(X(0.94),Y(0.06))),0.300,1.1,4.3,6.8,'arch')
    s.win(((X(0.14),Y(0.06)),(X(0.94),Y(0.06))),0.500,1.1,4.3,6.8,'arch')
    s.win(((X(0.14),Y(0.06)),(X(0.94),Y(0.06))),0.700,1.1,4.3,6.8,'arch')
    s.win(((X(0.14),Y(0.06)),(X(0.94),Y(0.06))),0.900,1.1,4.3,6.8,'arch')
    s.win(((X(0.94),Y(0.94)),(X(0.14),Y(0.94))),0.100,1.1,0.9,3.5,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.14),Y(0.94))),0.300,1.1,0.9,3.5,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.14),Y(0.94))),0.500,1.1,0.9,3.5,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.14),Y(0.94))),0.700,1.1,0.9,3.5,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.14),Y(0.94))),0.900,1.1,0.9,3.5,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.14),Y(0.94))),0.100,1.1,4.3,6.8,'arch')
    s.win(((X(0.94),Y(0.94)),(X(0.14),Y(0.94))),0.300,1.1,4.3,6.8,'arch')
    s.win(((X(0.94),Y(0.94)),(X(0.14),Y(0.94))),0.500,1.1,4.3,6.8,'arch')
    s.win(((X(0.94),Y(0.94)),(X(0.14),Y(0.94))),0.700,1.1,4.3,6.8,'arch')
    s.win(((X(0.94),Y(0.94)),(X(0.14),Y(0.94))),0.900,1.1,4.3,6.8,'arch')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.125,1.1,0.9,3.5,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.375,1.1,0.9,3.5,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.625,1.1,0.9,3.5,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.875,1.1,0.9,3.5,'rect')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.125,1.1,4.3,6.8,'arch')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.375,1.1,4.3,6.8,'arch')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.625,1.1,4.3,6.8,'arch')
    s.win(((X(0.94),Y(0.06)),(X(0.94),Y(0.94))),0.875,1.1,4.3,6.8,'arch')
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.06))),0.125,1.1,0.9,3.5,'rect')
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.06))),0.875,1.1,0.9,3.5,'rect')
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.06))),0.125,1.1,4.3,6.8,'arch')
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.06))),0.375,1.1,4.3,6.8,'arch')
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.06))),0.625,1.1,4.3,6.8,'arch')
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.06))),0.875,1.1,4.3,6.8,'arch')
    s.win(((X(0.14),Y(0.94)),(X(0.14),Y(0.06))),0.5,1.7,0.12,3.4,'door')
def finish(s):
    s.band(X(0.14),X(0.94),Y(0.06),Y(0.94),0,0.9,mat='trim',off=0.06)
    s.band(X(0.14),X(0.94),Y(0.06),Y(0.94),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    [s.column(X(0.03),Y(f),0,3.6,0.14) for f in (0.1,0.3,0.5,0.7,0.9)]; s.brackets(((X(0.08),Y(0.94)),(X(0.08),Y(0.06))),7.3,n=9); s.chimney(X(0.45),Y(0.35),8.2,9.6,0.7); s.chimney(X(0.65),Y(0.65),8.2,9.6,0.7)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-l largest discrepancy): label-lintel bands, scroll veranda and eave brackets, wide overhanging eave slab, and square veranda columns with rail.
    # brick label lintels, scroll/eave brackets, wide eave slab, square veranda columns + rail
    for h in (3.35,6.35):
        s.seg((X(0.125),Y(0.94)),(X(0.125),Y(0.06)),h,h+0.32,'trim'); s.seg((X(0.14),Y(0.045)),(X(0.94),Y(0.045)),h,h+0.32,'trim')
    s.brackets(((X(0.02),Y(0.94)),(X(0.02),Y(0.06))),3.55,n=11)
    s.brackets(((X(0.12),Y(0.94)),(X(0.12),Y(0.06))),7.25,n=11); s.brackets(((X(0.14),Y(0.04)),(X(0.94),Y(0.04))),7.25,n=11)
    s.box(X(0.09),X(0.99),Y(0.01),Y(0.99),7.5,7.78,mat='roof')
    for f in (0.1,0.3,0.5,0.7,0.9): s.box(X(0.005),X(0.055),Y(f)-0.16,Y(f)+0.16,0,3.6,mat='trim')
    s.rail(((X(0.03),Y(0.06)),(X(0.03),Y(0.94))),0.15,1.0,n=13)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.5m, total 9.6m from Section 7/photo proportions; Overture height 5.738122940063477.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
