#!/usr/bin/env python3
"""Wells County Courthouse (77001037), Railway St., N., Fessenden.
Evidence read/viewed 2026-12-30: 1895 two-story+attic+raised basement brick courthouse approx 56x74ft, battered fieldstone foundation, water table/string course, multiple hipped/gabled roof volumes, NW facade gable with Wells Co Courthouse 1895 legend and five 4-light windows, west hipped dormer half-timbered, segmental-arch windows with hood molds, paired paneled chimneys SW/NE joined by corbeled parapet gables, semicircular stair turret facade with white boarding/conical roof, entry arches. Photo viewed.
Match: assumptive: nearest footprint 11.1m score 28.9, rotated outline fits facade width+additions; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
judge gate), stage-5 fix of judge largest discrepancy; re-judge pending, no self-judging."""
import math, sys
from pathlib import Path
REF='77001037'; NAME='Wells County Courthouse'; GERS='04c1109f-fb6a-4246-989b-b2f17bfc1e6b'
ANG=-28; EAVE=8.6; TOTAL=13.8
WALL=[0.56, 0.34, 0.26, 1]; ROOF=[0.44, 0.4, 0.38, 1]; ACCENT=[0.82, 0.76, 0.66, 1]; TEXTURE='brick'
ANCHOR=(-99.6253789,47.648981)
FOOTPRINTS=[
 {"gersId": '04c1109f-fb6a-4246-989b-b2f17bfc1e6b', "version": 2, "outline": [[-99.6252513, 47.6490952], [-99.6254552, 47.6491686], [-99.6256328, 47.6489449], [-99.6254289, 47.6488715], [-99.6254003, 47.6489075], [-99.6253113, 47.6488755], [-99.6252312, 47.6489764], [-99.6253202, 47.6490084], [-99.6252513, 47.6490952]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000090000000452071e04e858c0cbfe2f8d15d347403e473f7507e858c0894be9f417d3474084d3275e0ae858c0f73361a010d347404adeef0607e858c03ae7a7380ed3474026dafa8e06e858c08750a5660fd347406fd4af1905e858c07cd6355a0ed34740161cb9c903e858c01bf09ea811d34740ce21043f05e858c0266a0eb512d347400452071e04e858c0cbfe2f8d15d34740',-99.6253789,47.648981)
T,_th=uv_transform(ANG)
_c,_s=math.cos(math.radians(ANG)),math.sin(math.radians(ANG))
UV=[(x*_c+y*_s,-x*_s+y*_c) for x,y in PTS]
U0=min(p[0] for p in UV); U1=max(p[0] for p in UV)
V0=min(p[1] for p in UV); V1=max(p[1] for p in UV)
WD=U1-U0; DP=V1-V0; CU=(U0+U1)/2; CV=(V0+V1)/2
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.08),X(0.92),Y(0.16),Y(0.94),0,EAVE)
    s.roof_hip(X(0.08),X(0.92),Y(0.16),Y(0.94),EAVE,12.2,4.2)
    s.cyl(X(0.5),Y(0.14),2.2,0,7.8,mat='wall',seg=14)

def identity(s):
    s.win(((X(0.08),Y(0.16)),(X(0.92),Y(0.16))),0.100,1.15,4.8,7.4,"arch",mat='roof')
    s.win(((X(0.08),Y(0.16)),(X(0.92),Y(0.16))),0.300,1.15,4.8,7.4,"arch",mat='roof')
    s.win(((X(0.08),Y(0.16)),(X(0.92),Y(0.16))),0.500,1.15,4.8,7.4,"arch",mat='roof')
    s.win(((X(0.08),Y(0.16)),(X(0.92),Y(0.16))),0.700,1.15,4.8,7.4,"arch",mat='roof')
    s.win(((X(0.08),Y(0.16)),(X(0.92),Y(0.16))),0.900,1.15,4.8,7.4,"arch",mat='roof')
    s.win(((X(0.08),Y(0.16)),(X(0.92),Y(0.16))),0.125,1.3,1.4,3.8,"arch",mat='roof')
    s.win(((X(0.08),Y(0.16)),(X(0.92),Y(0.16))),0.375,1.3,1.4,3.8,"arch",mat='roof')
    s.win(((X(0.08),Y(0.16)),(X(0.92),Y(0.16))),0.625,1.3,1.4,3.8,"arch",mat='roof')
    s.win(((X(0.08),Y(0.16)),(X(0.92),Y(0.16))),0.875,1.3,1.4,3.8,"arch",mat='roof')
    s.win(((X(0.92),Y(0.16)),(X(0.92),Y(0.94))),0.100,1.15,4.8,7.4,"arch",mat='roof')
    s.win(((X(0.92),Y(0.16)),(X(0.92),Y(0.94))),0.300,1.15,4.8,7.4,"arch",mat='roof')
    s.win(((X(0.92),Y(0.16)),(X(0.92),Y(0.94))),0.500,1.15,4.8,7.4,"arch",mat='roof')
    s.win(((X(0.92),Y(0.16)),(X(0.92),Y(0.94))),0.700,1.15,4.8,7.4,"arch",mat='roof')
    s.win(((X(0.92),Y(0.16)),(X(0.92),Y(0.94))),0.900,1.15,4.8,7.4,"arch",mat='roof')
    s.win(((X(0.08),Y(0.94)),(X(0.08),Y(0.16))),0.100,1.15,4.8,7.4,"arch",mat='roof')
    s.win(((X(0.08),Y(0.94)),(X(0.08),Y(0.16))),0.300,1.15,4.8,7.4,"arch",mat='roof')
    s.win(((X(0.08),Y(0.94)),(X(0.08),Y(0.16))),0.500,1.15,4.8,7.4,"arch",mat='roof')
    s.win(((X(0.08),Y(0.94)),(X(0.08),Y(0.16))),0.700,1.15,4.8,7.4,"arch",mat='roof')
    s.win(((X(0.08),Y(0.94)),(X(0.08),Y(0.16))),0.900,1.15,4.8,7.4,"arch",mat='roof')
    s.win(((X(0.08),Y(0.16)),(X(0.92),Y(0.16))),0.5,1.7,0.9,3.9,"door")

def finish(s):
    s.cone(X(0.5),Y(0.14),2.4,7.8,9.4,mat='roof',seg=14)
    s.dormer(X(0.5),Y(0.10),'S',8.8,w=3.2,h=2.0,depth=2.0)
    s.band(X(0.08),X(0.92),Y(0.16),Y(0.94),0,1.2,mat='trim',off=0.07)
    s.band(X(0.08),X(0.92),Y(0.16),Y(0.94),4.15,4.5,mat='trim',off=0.06)
    s.steps(((X(0.08),Y(0.16)),(X(0.92),Y(0.16))),0.5,w=3.4,top=0.9,n=4)

def stage5_fix(s):
    # Stage-5 fix: paired paneled chimneys joined by corbeled parapet gables (replacing floating chimneys), facade gable+legend+5 lights, hood-mold banding
    for x0,x1 in ((0.052,0.098),(0.902,0.948)):
        for y0,y1 in ((0.30,0.368),(0.472,0.54)):
            s.box(X(x0),X(x1),Y(y0),Y(y1),0,13.1,mat='wall')
            s.box(X(x0-0.008),X(x1+0.008),Y(y0+0.025),Y(y1-0.025),9.6,12.55,mat='accent')
            s.box(X(x0-0.012),X(x1+0.012),Y(y0-0.008),Y(y1+0.008),12.85,13.25,mat='trim')
        s.box(X(x0),X(x1),Y(0.368),Y(0.472),11.55,12.45,mat='wall')
        s.roof_gable(X(x0),X(x1),Y(0.358),Y(0.482),12.45,13.35,axis='v')
    s.walls(X(0.38),X(0.62),Y(0.07),Y(0.22),8.4,11.1)
    s.roof_gable(X(0.38),X(0.62),Y(0.07),Y(0.22),11.1,12.55,axis='v')
    s.box(X(0.41),X(0.59),Y(0.045),Y(0.08),10.55,11.05,mat='trim')
    for t in (0.14,0.32,0.5,0.68,0.86):
        s.win(((X(0.38),Y(0.07)),(X(0.62),Y(0.07))),t,0.58,9.35,10.4,"rect",mat='roof')
    for seg in (((X(0.08),Y(0.16)),(X(0.92),Y(0.16))),((X(0.92),Y(0.16)),(X(0.92),Y(0.94))),((X(0.08),Y(0.94)),(X(0.08),Y(0.16)))):
        for t in (0.1,0.3,0.5,0.7,0.9):
            s.win(seg,t,1.3,4.7,7.55,"arch",mat='roof')
    s.band(X(0.08),X(0.92),Y(0.16),Y(0.94),7.55,7.85,mat='trim',off=0.09)
    s.cyl(X(0.5),Y(0.14),2.28,5.9,7.85,mat='trim',seg=14)
    s.win(((X(0.08),Y(0.16)),(X(0.92),Y(0.16))),0.5,1.95,0.7,4.05,"arch",mat='roof')

def build():
    s=make(); massing(s); identity(s); finish(s); stage5_fix(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.6m, total 13.8m from Section 7/photo proportions; Overture height 5.09m.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
