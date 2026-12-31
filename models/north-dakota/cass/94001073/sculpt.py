#!/usr/bin/env python3
"""Lindemann, Robert, House (94001073), 1.5 mi. E and 2.75 mi. N of Enderlin, Enderlin.
Evidence read/viewed 2026-12-30: 1913 Lindemann House: Queen Anne cross-gabled wood house, octagonal corner turret with conical cap, wrap-around porch on paired Doric columns, cornice returns, decorative shingle turret base, 1/1 sash, three full stories; photo viewed.
Match: held: assumptive nearest footprint 6.4m, score 33.6 (below 34). Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-l); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='94001073'; NAME='Lindemann, Robert, House'; GERS='d0b45c64-ee94-4534-a3a2-a95059f6fba9'
ANG=0; EAVE=8.0; TOTAL=12.4
WALL=[0.9, 0.89, 0.84, 1]; ROOF=[0.42, 0.4, 0.38, 1]; ACCENT=[0.94, 0.93, 0.88, 1]; TEXTURE='wood'
ANCHOR=(-97.57589125,46.66899875)
FOOTPRINTS=[{"gersId": 'd0b45c64-ee94-4534-a3a2-a95059f6fba9', "version": 4, "outline": [[-97.575758, 46.668947], [-97.57576, 46.669053], [-97.576024, 46.669051], [-97.576023, 46.668944], [-97.575758, 46.668947]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('01030000000100000005000000431a1538d96458c0f0e0270ea055474014967840d96458c035255987a3554740836dc493dd6458c0952d9276a35547409baf928fdd6458c07f6dfdf49f554740431a1538d96458c0f0e0270ea0554740',-97.57589125,46.66899875)
T,_th=uv_transform(ANG)
UV=PTS
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.06),X(0.88),Y(0.16),Y(0.94),0,EAVE)
    s.roof_gable(X(0.06),X(0.88),Y(0.16),Y(0.94),EAVE,9.98,axis='u')
    s.cyl(X(0.88),Y(0.14),1.55,0,9.0,mat='wall',seg=8); s.cone(X(0.88),Y(0.14),1.85,9.0,TOTAL,mat='roof',seg=8); s.box(X(0.02),X(0.98),Y(0.0),Y(0.18),3.6,3.9,mat='roof')
def identity(s):
    s.win(((X(0.06),Y(0.16)),(X(0.88),Y(0.16))),0.125,1.1,0.9,3.4,'rect')
    s.win(((X(0.06),Y(0.16)),(X(0.88),Y(0.16))),0.875,1.1,0.9,3.4,'rect')
    s.win(((X(0.06),Y(0.16)),(X(0.88),Y(0.16))),0.125,1.1,4.2,6.7,'rect')
    s.win(((X(0.06),Y(0.16)),(X(0.88),Y(0.16))),0.375,1.1,4.2,6.7,'rect')
    s.win(((X(0.06),Y(0.16)),(X(0.88),Y(0.16))),0.625,1.1,4.2,6.7,'rect')
    s.win(((X(0.06),Y(0.16)),(X(0.88),Y(0.16))),0.875,1.1,4.2,6.7,'rect')
    s.win(((X(0.06),Y(0.16)),(X(0.88),Y(0.16))),0.125,0.9,7.2,8.6,'rect')
    s.win(((X(0.06),Y(0.16)),(X(0.88),Y(0.16))),0.375,0.9,7.2,8.6,'rect')
    s.win(((X(0.06),Y(0.16)),(X(0.88),Y(0.16))),0.625,0.9,7.2,8.6,'rect')
    s.win(((X(0.06),Y(0.16)),(X(0.88),Y(0.16))),0.875,0.9,7.2,8.6,'rect')
    s.win(((X(0.88),Y(0.94)),(X(0.06),Y(0.94))),0.125,1.1,0.9,3.4,'rect')
    s.win(((X(0.88),Y(0.94)),(X(0.06),Y(0.94))),0.375,1.1,0.9,3.4,'rect')
    s.win(((X(0.88),Y(0.94)),(X(0.06),Y(0.94))),0.625,1.1,0.9,3.4,'rect')
    s.win(((X(0.88),Y(0.94)),(X(0.06),Y(0.94))),0.875,1.1,0.9,3.4,'rect')
    s.win(((X(0.88),Y(0.94)),(X(0.06),Y(0.94))),0.125,1.1,4.2,6.7,'rect')
    s.win(((X(0.88),Y(0.94)),(X(0.06),Y(0.94))),0.375,1.1,4.2,6.7,'rect')
    s.win(((X(0.88),Y(0.94)),(X(0.06),Y(0.94))),0.625,1.1,4.2,6.7,'rect')
    s.win(((X(0.88),Y(0.94)),(X(0.06),Y(0.94))),0.875,1.1,4.2,6.7,'rect')
    s.win(((X(0.88),Y(0.94)),(X(0.06),Y(0.94))),0.125,0.9,7.2,8.6,'rect')
    s.win(((X(0.88),Y(0.94)),(X(0.06),Y(0.94))),0.375,0.9,7.2,8.6,'rect')
    s.win(((X(0.88),Y(0.94)),(X(0.06),Y(0.94))),0.625,0.9,7.2,8.6,'rect')
    s.win(((X(0.88),Y(0.94)),(X(0.06),Y(0.94))),0.875,0.9,7.2,8.6,'rect')
    s.win(((X(0.88),Y(0.16)),(X(0.88),Y(0.94))),0.167,1.1,0.9,3.4,'rect')
    s.win(((X(0.88),Y(0.16)),(X(0.88),Y(0.94))),0.500,1.1,0.9,3.4,'rect')
    s.win(((X(0.88),Y(0.16)),(X(0.88),Y(0.94))),0.833,1.1,0.9,3.4,'rect')
    s.win(((X(0.88),Y(0.16)),(X(0.88),Y(0.94))),0.167,1.1,4.2,6.7,'rect')
    s.win(((X(0.88),Y(0.16)),(X(0.88),Y(0.94))),0.500,1.1,4.2,6.7,'rect')
    s.win(((X(0.88),Y(0.16)),(X(0.88),Y(0.94))),0.833,1.1,4.2,6.7,'rect')
    s.win(((X(0.88),Y(0.16)),(X(0.88),Y(0.94))),0.167,0.9,7.2,8.6,'rect')
    s.win(((X(0.88),Y(0.16)),(X(0.88),Y(0.94))),0.500,0.9,7.2,8.6,'rect')
    s.win(((X(0.88),Y(0.16)),(X(0.88),Y(0.94))),0.833,0.9,7.2,8.6,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.16))),0.167,1.1,0.9,3.4,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.16))),0.500,1.1,0.9,3.4,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.16))),0.833,1.1,0.9,3.4,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.16))),0.167,1.1,4.2,6.7,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.16))),0.500,1.1,4.2,6.7,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.16))),0.833,1.1,4.2,6.7,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.16))),0.167,0.9,7.2,8.6,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.16))),0.500,0.9,7.2,8.6,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.16))),0.833,0.9,7.2,8.6,'rect')
    s.win(((X(0.06),Y(0.16)),(X(0.88),Y(0.16))),0.5,1.7,0.12,3.4,'door')
def finish(s):
    s.band(X(0.06),X(0.88),Y(0.16),Y(0.94),0,0.9,mat='trim',off=0.06)
    s.band(X(0.06),X(0.88),Y(0.16),Y(0.94),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    [s.column(X(f),Y(0.03),0,3.6,0.13) for f in (0.08,0.30,0.52,0.74)]; s.dormer(X(0.35),Y(0.18),'S',8.2,w=1.3,h=1.5,depth=1.5); s.chimney(X(0.55),Y(0.6),9.5,11.4,0.7)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-l largest discrepancy): cross-gabled E wing roof, cornice-return blocks, decorative shingle turret base with trim rings, paired porch columns with rail, and regular upper sash.
    # cross-gable over E wing, cornice returns, shingled turret base, paired porch columns, sash
    s.roof_gable(X(0.52),X(0.90),Y(0.14),Y(0.96),EAVE,10.5,axis='v',over=0.3)
    for fx in (0.06,0.88):
        s.box(X(fx)-0.3,X(fx)+0.3,Y(0.12),Y(0.22),7.55,8.05,mat='trim')
    s.cyl(X(0.88),Y(0.14),1.68,0,3.3,mat='roof',seg=8)
    s.cyl(X(0.88),Y(0.14),1.74,3.3,3.55,mat='trim',seg=8); s.cyl(X(0.88),Y(0.14),1.62,6.2,6.45,mat='trim',seg=8)
    for f in (0.08,0.30,0.52,0.74): s.column(X(f)+0.28,Y(0.03),0,3.6,0.11)
    s.rail(((X(0.04),Y(0.02)),(X(0.84),Y(0.02))),0.15,1.0,n=13)
    for i in range(4): s.win(((X(0.06),Y(0.145)),(X(0.88),Y(0.145))),0.16+0.22*i,1.0,4.4,6.9,'rect')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 8.0m, total 12.4m from Section 7/photo proportions; Overture height 5.838488578796387.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
