#!/usr/bin/env python3
"""US Post Office--Oakes (89001753), 611 Main Ave., Oakes.
Evidence read/viewed 2026-12-30: One-story red-brick post office facing south on Main Ave mid-block, American bond, 12/8 windows, concrete front steps/cheek blocks, bronze lamps, limestone date/name block, stone-coped parapet, flat rubber-membrane roof, central entry. Photo viewed.
Match: reassigned by name-sim 0.70 'Oakes Post Office' 31.5m; nearest Starion bank footprint rejected; held. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u at ANG degrees from east, v 90deg CCW from u; X(f)/Y(f) map 0..1
across footprint UV extents. No procedural generator; explicit massing,
identity and finish below from the evidence above. Rounds: stage-1 massing,
stage-2 identity/openings, stage-3 materials/finish candidate (no stage-4;
judge gate), stage-5 fix of judge largest discrepancy; re-judge pending, no self-judging."""
import math, sys
from pathlib import Path
REF='89001753'; NAME='US Post Office--Oakes'; GERS='68eb0b69-fafd-471e-a7b3-036023209611'
ANG=0; EAVE=5.2; TOTAL=6.0
WALL=[0.56, 0.3, 0.24, 1]; ROOF=[0.36, 0.35, 0.34, 1]; ACCENT=[0.85, 0.82, 0.74, 1]; TEXTURE='brick'
ANCHOR=(-98.0912846625,46.139143525)
FOOTPRINTS=[
 {"gersId": '68eb0b69-fafd-471e-a7b3-036023209611', "version": 2, "outline": [[-98.0913297, 46.139242], [-98.0913303, 46.1391629], [-98.0913815, 46.139163], [-98.0913826, 46.1390071], [-98.0912055, 46.1390066], [-98.0912044, 46.1391625], [-98.0912219, 46.1391625], [-98.0912214, 46.1392416], [-98.0913297, 46.139242]]},
]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000009000000d3a98658d88558c0651d8eaed211474091e80a5bd88558c084280417d0114740677dca31d98558c019e8da17d01147401a9b6736d98558c0b63412fcca114740c8ed974fd68558c0ce76e0f7ca11474015d0fa4ad68558c0302aa913d0114740744b6194d68558c0302aa913d0114740806c4892d68558c0111f33abd2114740d3a98658d88558c0651d8eaed2114740',-98.0912846625,46.139143525)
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
    s.walls(X(0.06),X(0.94),Y(0.04),Y(0.72),0,EAVE)
    s.box(X(0.06),X(0.94),Y(0.04),Y(0.72),EAVE,EAVE+0.4,mat='roof')
    s.walls(X(0.24),X(0.76),Y(0.72),Y(0.97),0,4.4)
    s.box(X(0.24),X(0.76),Y(0.72),Y(0.97),4.4,4.8,mat='roof')

def identity(s):
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.100,1.25,1.5,4.3,"rect",mat='roof')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.300,1.25,1.5,4.3,"rect",mat='roof')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.500,1.25,1.5,4.3,"rect",mat='roof')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.700,1.25,1.5,4.3,"rect",mat='roof')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.900,1.25,1.5,4.3,"rect",mat='roof')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.72))),0.100,1.15,1.5,4.3,"rect",mat='roof')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.72))),0.300,1.15,1.5,4.3,"rect",mat='roof')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.72))),0.500,1.15,1.5,4.3,"rect",mat='roof')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.72))),0.700,1.15,1.5,4.3,"rect",mat='roof')
    s.win(((X(0.94),Y(0.04)),(X(0.94),Y(0.72))),0.900,1.15,1.5,4.3,"rect",mat='roof')
    s.win(((X(0.06),Y(0.72)),(X(0.06),Y(0.04))),0.100,1.15,1.5,4.3,"rect",mat='roof')
    s.win(((X(0.06),Y(0.72)),(X(0.06),Y(0.04))),0.300,1.15,1.5,4.3,"rect",mat='roof')
    s.win(((X(0.06),Y(0.72)),(X(0.06),Y(0.04))),0.500,1.15,1.5,4.3,"rect",mat='roof')
    s.win(((X(0.06),Y(0.72)),(X(0.06),Y(0.04))),0.700,1.15,1.5,4.3,"rect",mat='roof')
    s.win(((X(0.06),Y(0.72)),(X(0.06),Y(0.04))),0.900,1.15,1.5,4.3,"rect",mat='roof')
    s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.5,1.7,0.15,3.5,"door")

def finish(s):
    s.band(X(0.06),X(0.94),Y(0.04),Y(0.72),4.85,5.25,mat='trim',off=0.09)
    s.box(X(0.42),X(0.58),Y(0.02),Y(0.06),4.25,4.85,mat='trim')
    s.steps(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),0.5,w=3.0,top=0.7,n=3)
    s.chimney(X(0.78),Y(0.62),5.2,TOTAL,0.8)

def stage5_fix(s):
    # Stage-5 fix: limestone name/date block, bronze lamps, cheek blocks, stone coping, symmetric front
    s.box(X(0.37),X(0.63),Y(0.008),Y(0.05),4.1,4.95,mat='trim')
    s.box(X(0.43),X(0.57),Y(-0.005),Y(0.025),4.32,4.75,mat='accent')
    for f in (0.36,0.64):
        s.cyl(X(f),Y(-0.02),0.09,0,2.55,mat='roof',seg=8)
        s.cone(X(f),Y(-0.02),0.3,2.55,3.0,mat='trim',seg=8)
        s.box(X(f)-0.55,X(f)+0.55,Y(-0.06),Y(0.03),0,0.95,mat='trim')
    s.band(X(0.06),X(0.94),Y(0.04),Y(0.72),5.2,5.58,mat='trim',off=0.15)
    s.band(X(0.24),X(0.76),Y(0.72),Y(0.97),4.4,4.72,mat='trim',off=0.1)
    for t in (0.12,0.32,0.68,0.88):
        s.win(((X(0.06),Y(0.04)),(X(0.94),Y(0.04))),t,1.4,1.45,4.35,"rect",mat='roof')
    for f in (0.44,0.56):
        s.box(X(f)-0.18,X(f)+0.18,Y(0.015),Y(0.055),0,4.05,mat='trim')
    s.win(((X(0.24),Y(0.97)),(X(0.76),Y(0.97))),0.5,2.4,0.15,3.4,"door")

def build():
    s=make(); massing(s); identity(s); finish(s); stage5_fix(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 5.2m, total 6.0m from Section 7/photo proportions; Overture height 5.59m.',photo_credit='NRHP nomination Photos PDF / Section 7')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate"))
if __name__=="__main__":
    main()
