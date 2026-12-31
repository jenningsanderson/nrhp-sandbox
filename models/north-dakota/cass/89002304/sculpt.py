#!/usr/bin/env python3
"""Watts Free Library (89002304), 101 3rd St. N., Leonard.
Evidence read/viewed 2026-12-30: 1911 Watts Free Library: 1-story concrete-block, white with green rock-faced quoins, hipped scalloped metal-shingle roof painted silver, deep scalloped-trim soffits, projecting entry vestibule with shallow gable, Stick truss and LIBRARY 1911 blocks, broad diamond-pane windows; photo viewed.
Match: held: assumptive nearest footprint 10.7m, score 29.3 (below 34). Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-l); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='89002304'; NAME='Watts Free Library'; GERS='e59cb694-e1c0-48e7-882d-a878941544be'
ANG=0; EAVE=3.6; TOTAL=5.9
WALL=[0.92, 0.91, 0.86, 1]; ROOF=[0.72, 0.74, 0.72, 1]; ACCENT=[0.3, 0.48, 0.38, 1]; TEXTURE='stone'
ANCHOR=(-97.24639397499999,46.6532732)
FOOTPRINTS=[{"gersId": 'e59cb694-e1c0-48e7-882d-a878941544be', "version": 1, "outline": [[-97.2463866, 46.6533168], [-97.2464518, 46.6532919], [-97.2464014, 46.6532296], [-97.2463361, 46.6532545], [-97.2463866, 46.6533168]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('010300000001000000050000000c4b4dccc44f58c0b4f688e29f5347409542c5ddc54f58c0f09ea8119f53474012ac600ac54f58c0bc630c079d534740bf547df8c34f58c080bbecd79d5347400c4b4dccc44f58c0b4f688e29f534740',-97.24639397499999,46.6532732)
T,_th=uv_transform(ANG)
UV=PTS
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.06),X(0.94),Y(0.14),Y(0.94),0,EAVE)
    s.roof_hip(X(0.06),X(0.94),Y(0.14),Y(0.94),EAVE,TOTAL,min(WD,DP)*0.28)
    s.walls(X(0.38),X(0.62),Y(0.0),Y(0.18),0,3.4); s.roof_gable(X(0.36),X(0.64),Y(0.0),Y(0.20),3.4,4.6,axis='v',over=0.15)
def identity(s):
    s.win(((X(0.06),Y(0.14)),(X(0.94),Y(0.14))),0.167,1.5,0.9,2.9,'rect')
    s.win(((X(0.06),Y(0.14)),(X(0.94),Y(0.14))),0.833,1.5,0.9,2.9,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.167,1.5,0.9,2.9,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.500,1.5,0.9,2.9,'rect')
    s.win(((X(0.94),Y(0.94)),(X(0.06),Y(0.94))),0.833,1.5,0.9,2.9,'rect')
    s.win(((X(0.94),Y(0.14)),(X(0.94),Y(0.94))),0.167,1.5,0.9,2.9,'rect')
    s.win(((X(0.94),Y(0.14)),(X(0.94),Y(0.94))),0.500,1.5,0.9,2.9,'rect')
    s.win(((X(0.94),Y(0.14)),(X(0.94),Y(0.94))),0.833,1.5,0.9,2.9,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.14))),0.167,1.5,0.9,2.9,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.14))),0.500,1.5,0.9,2.9,'rect')
    s.win(((X(0.06),Y(0.94)),(X(0.06),Y(0.14))),0.833,1.5,0.9,2.9,'rect')
    s.win(((X(0.06),Y(0.14)),(X(0.94),Y(0.14))),0.5,1.7,0.12,3.3,'door')
def finish(s):
    s.band(X(0.06),X(0.94),Y(0.14),Y(0.94),0,0.9,mat='trim',off=0.06)
    s.band(X(0.06),X(0.94),Y(0.14),Y(0.94),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.win(((X(0.38),Y(0.02)),(X(0.62),Y(0.02))),0.5,1.0,0.2,2.6,'door'); s.band(X(0.06),X(0.94),Y(0.10),Y(0.94),3.25,3.65,mat='trim',off=0.10)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-l largest discrepancy): green quoin blocks at all corners, Stick truss in the entry gable, LIBRARY 1911 sign blocks, scalloped soffit blocks, broad flanking windows and entry steps.
    # green rock-faced quoins, Stick truss + LIBRARY 1911 blocks, scalloped soffits, broad windows
    for i in range(4):
        h=0.25+0.85*i
        for fx in (0.06,0.94):
            for fy in (0.14,0.94): s.box(X(fx)-0.28,X(fx)+0.28,Y(fy)-0.28,Y(fy)+0.28,h,h+0.55,mat='accent')
    s.box(X(0.485),X(0.515),Y(-0.015),Y(0.015),2.6,4.45,mat='trim')
    s.box(X(0.39),X(0.61),Y(-0.015),Y(0.015),3.35,3.6,mat='trim')
    for i in range(4):
        s.box(X(0.42+0.03*i),X(0.45+0.03*i),Y(-0.015),Y(0.015),3.6+0.2*i,3.85+0.2*i,mat='trim')
        s.box(X(0.55-0.03*i),X(0.58-0.03*i),Y(-0.015),Y(0.015),3.6+0.2*i,3.85+0.2*i,mat='trim')
    s.box(X(0.36),X(0.64),Y(-0.02),Y(0.01),2.75,3.3,mat='accent')
    for i in range(7): s.box(X(0.385+0.035*i),X(0.405+0.035*i),Y(-0.035),Y(-0.015),2.88,3.18,mat='trim')
    for i in range(12): s.box(X(0.08+0.075*i),X(0.125+0.075*i),Y(0.10),Y(0.14),3.3,3.62,mat='trim')
    s.win(((X(0.06),Y(0.125)),(X(0.94),Y(0.125))),0.2,1.5,1.0,2.9,'rect'); s.win(((X(0.06),Y(0.125)),(X(0.94),Y(0.125))),0.8,1.5,1.0,2.9,'rect')
    s.steps(((X(0.38),Y(0.0)),(X(0.62),Y(0.0))),0.5,w=2.2,top=0.55,n=3)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 3.6m, total 5.9m from Section 7/photo proportions; Overture height None.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
