#!/usr/bin/env python3
"""Anderson, George and Beth, House (100001221), 1458 S. River Rd., Fargo.
Evidence read/viewed 2026-12-30: L-shaped bi-level modern house, light-red smooth Norman brick horizontal courses, overhanging cantilevered flat roofs, clerestory windows, 76ft solid brick NW wall, large glass to deck/river, prow-like pointed living level; Section 7 + aerial/plan photos viewed.
Match: certain: point-in named footprint, score 107.5. Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-l); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='100001221'; NAME='Anderson, George and Beth, House'; GERS='bc25f230-3a8a-456e-a31d-434c691fd0aa'
ANG=0; EAVE=4.2; TOTAL=5.4
WALL=[0.68, 0.38, 0.3, 1]; ROOF=[0.55, 0.22, 0.16, 1]; ACCENT=[0.32, 0.48, 0.54, 1]; TEXTURE='brick'
ANCHOR=(-96.78217321,46.85832965)
FOOTPRINTS=[{"gersId": 'bc25f230-3a8a-456e-a31d-434c691fd0aa', "version": 2, "outline": [[-96.7821099, 46.8584445], [-96.7821697, 46.8584408], [-96.7823665, 46.8582984], [-96.7822885, 46.858248], [-96.7822523, 46.8582741], [-96.7821465, 46.8582058], [-96.7820579, 46.8582699], [-96.7821509, 46.85833], [-96.7820789, 46.8583822], [-96.782111, 46.8584028], [-96.7821099, 46.8584445]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000b0000002e98ae160e3258c02d776682e16d4740045b80110f3258c0aac65c63e16d47401abff04a123258c0c51ad3b8dc6d47405de2c803113258c0c0ed0912db6d4740216ef36b103258c07e40fbecdb6d4740938b31b00e3258c0671e0ab0d96d47400505943c0d3258c013d2bfc9db6d47405e02a6c20e3258c07d96e7c1dd6d47401199a8940d3258c0f93bca77df6d4740e1b54b1b0e3258c0bd659824e06d47402e98ae160e3258c02d776682e16d4740',-96.78217321,46.85832965)
T,_th=uv_transform(ANG)
UV=PTS
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.08),X(0.92),Y(0.08),Y(0.92),0,EAVE)
    s.box(X(0.08),X(0.92),Y(0.08),Y(0.92),EAVE,EAVE+0.45,mat='roof')
    s.box(X(0.02),X(0.98),Y(0.02),Y(0.98),4.2,4.55,mat='roof'); s.walls(X(0.45),X(0.92),Y(0.45),Y(0.92),4.2,5.0); s.box(X(0.42),X(0.95),Y(0.42),Y(0.95),5.0,5.4,mat='roof')
def identity(s):
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.083,1.8,0.7,2.9,'rect')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.250,1.8,0.7,2.9,'rect')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.750,1.8,0.7,2.9,'rect')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.917,1.8,0.7,2.9,'rect')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.083,1.8,3.3,4.0,'rect')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.250,1.8,3.3,4.0,'rect')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.417,1.8,3.3,4.0,'rect')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.583,1.8,3.3,4.0,'rect')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.750,1.8,3.3,4.0,'rect')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.917,1.8,3.3,4.0,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.083,1.8,0.7,2.9,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.250,1.8,0.7,2.9,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.417,1.8,0.7,2.9,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.583,1.8,0.7,2.9,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.750,1.8,0.7,2.9,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.917,1.8,0.7,2.9,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.083,1.8,3.3,4.0,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.250,1.8,3.3,4.0,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.417,1.8,3.3,4.0,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.583,1.8,3.3,4.0,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.750,1.8,3.3,4.0,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.917,1.8,3.3,4.0,'rect')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.100,1.8,0.7,2.9,'rect')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.300,1.8,0.7,2.9,'rect')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.500,1.8,0.7,2.9,'rect')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.700,1.8,0.7,2.9,'rect')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.900,1.8,0.7,2.9,'rect')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.100,1.8,3.3,4.0,'rect')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.300,1.8,3.3,4.0,'rect')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.500,1.8,3.3,4.0,'rect')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.700,1.8,3.3,4.0,'rect')
    s.win(((X(0.92),Y(0.08)),(X(0.92),Y(0.92))),0.900,1.8,3.3,4.0,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.100,1.8,0.7,2.9,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.300,1.8,0.7,2.9,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.500,1.8,0.7,2.9,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.700,1.8,0.7,2.9,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.900,1.8,0.7,2.9,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.100,1.8,3.3,4.0,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.300,1.8,3.3,4.0,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.500,1.8,3.3,4.0,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.700,1.8,3.3,4.0,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.08))),0.900,1.8,3.3,4.0,'rect')
    s.win(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.5,1.7,0.12,3.3,'door')
def finish(s):
    s.band(X(0.08),X(0.92),Y(0.08),Y(0.92),0,0.9,mat='trim',off=0.06)
    s.band(X(0.08),X(0.92),Y(0.08),Y(0.92),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.band(X(0.08),X(0.92),Y(0.08),Y(0.92),3.15,3.45,mat='accent',off=0.08)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-l largest discrepancy): glass prow and river glass wall with mullions, deck with rail/columns, clerestory band, and red cantilevered roof planes (accent now glass).
    # glass prow + river glass wall + deck (S), red cantilever roofs in palette
    s.prism([(X(0.52),Y(0.10)),(X(0.94),Y(0.10)),(X(0.73),Y(-0.07))],0.3,4.0,mat='accent',cap='roof')
    for f in (0.56,0.66,0.76,0.86): s.box(X(f)-0.09,X(f)+0.09,Y(0.06),Y(0.10),0.3,4.05,mat='trim')
    s.box(X(0.40),X(0.99),Y(-0.10),Y(0.10),2.15,2.42,mat='roof')
    s.rail(((X(0.42),Y(-0.08)),(X(0.97),Y(-0.08))),2.42,3.3,n=13)
    for f in (0.45,0.70,0.95): s.column(X(f),Y(-0.06),0,2.15,0.13)
    s.seg((X(0.45),Y(0.44)),(X(0.92),Y(0.44)),4.35,4.95,'accent')  # clerestory
    s.box(X(0.0),X(1.0),Y(0.0),Y(1.0),4.55,4.8,mat='roof')  # cantilever roof plane
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 4.2m, total 5.4m from Section 7/photo proportions; Overture height 4.723758220672607.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
