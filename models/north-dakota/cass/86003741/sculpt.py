#!/usr/bin/env python3
"""Fargo City Detention Hospital (86003741), 57 Eleventh Ave. N, Fargo.
Evidence read/viewed 2026-12-30: Fargo City Detention Hospital: 2-story brick/concrete, functional plan, little ornament except Corinthian porch columns, raised entry porch with steps, tall rectangular windows, plain parapet/hipped roof; photo viewed.
Match: held: assumptive nearest footprint 9.9m, score 30.1 (below 34). Anchor = footprint ring vertex-mean, never NRHP point.
Frame u east, v north; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-l); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='86003741'; NAME='Fargo City Detention Hospital'; GERS='15bb5b1a-eeb2-45bd-881d-b6cffbd09ce0'
ANG=0; EAVE=7.0; TOTAL=9.0
WALL=[0.55, 0.33, 0.26, 1]; ROOF=[0.4, 0.38, 0.36, 1]; ACCENT=[0.9, 0.88, 0.82, 1]; TEXTURE='brick'
ANCHOR=(-96.77754261666666,46.88916386666667)
FOOTPRINTS=[{"gersId": '15bb5b1a-eeb2-45bd-881d-b6cffbd09ce0', "version": 2, "outline": [[-96.777495, 46.889035], [-96.7774951, 46.8890739], [-96.7774378, 46.889074], [-96.7774383, 46.8892495], [-96.7774999, 46.8892495], [-96.7775001, 46.8893018], [-96.7775815, 46.8893017], [-96.7775814, 46.8892494], [-96.7776518, 46.8892493], [-96.7776513, 46.8890737], [-96.7775897, 46.8890738], [-96.7775895, 46.8890348], [-96.777495, 46.889035]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000d0000006d73637ac23158c0ebff1ce6cb71474037d3ce7ac23158c0141d6e2ccd714740266b798ac13158c0a9dc442dcd7147401a4a928cc13158c0ff3d78edd27147402bc9f08ec23158c0ff3d78edd2714740c088c78fc23158c010a331a4d4714740601e32e5c33158c07be35aa3d471474096bec6e4c33158c06a7ea1ecd27147403c2b0e0cc53158c0d6becaebd2714740484cf509c53158c0ea9dc02acd71474036cd9607c43158c07f5d972bcd714740a20dc006c43158c0c1806fe4cb7147406d73637ac23158c0ebff1ce6cb714740',-96.77754261666666,46.88916386666667)
T,_th=uv_transform(ANG)
UV=PTS
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.08),X(0.92),Y(0.14),Y(0.92),0,EAVE)
    s.roof_hip(X(0.08),X(0.92),Y(0.14),Y(0.92),EAVE,TOTAL,min(WD,DP)*0.28)
    s.box(X(0.35),X(0.65),Y(0.0),Y(0.16),3.6,3.9,mat='roof')
def identity(s):
    s.win(((X(0.08),Y(0.14)),(X(0.92),Y(0.14))),0.125,1.1,0.9,3.3,'rect')
    s.win(((X(0.08),Y(0.14)),(X(0.92),Y(0.14))),0.875,1.1,0.9,3.3,'rect')
    s.win(((X(0.08),Y(0.14)),(X(0.92),Y(0.14))),0.125,1.1,4.1,6.4,'rect')
    s.win(((X(0.08),Y(0.14)),(X(0.92),Y(0.14))),0.375,1.1,4.1,6.4,'rect')
    s.win(((X(0.08),Y(0.14)),(X(0.92),Y(0.14))),0.625,1.1,4.1,6.4,'rect')
    s.win(((X(0.08),Y(0.14)),(X(0.92),Y(0.14))),0.875,1.1,4.1,6.4,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.125,1.1,0.9,3.3,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.375,1.1,0.9,3.3,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.625,1.1,0.9,3.3,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.875,1.1,0.9,3.3,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.125,1.1,4.1,6.4,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.375,1.1,4.1,6.4,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.625,1.1,4.1,6.4,'rect')
    s.win(((X(0.92),Y(0.92)),(X(0.08),Y(0.92))),0.875,1.1,4.1,6.4,'rect')
    s.win(((X(0.92),Y(0.14)),(X(0.92),Y(0.92))),0.083,1.1,0.9,3.3,'rect')
    s.win(((X(0.92),Y(0.14)),(X(0.92),Y(0.92))),0.250,1.1,0.9,3.3,'rect')
    s.win(((X(0.92),Y(0.14)),(X(0.92),Y(0.92))),0.417,1.1,0.9,3.3,'rect')
    s.win(((X(0.92),Y(0.14)),(X(0.92),Y(0.92))),0.583,1.1,0.9,3.3,'rect')
    s.win(((X(0.92),Y(0.14)),(X(0.92),Y(0.92))),0.750,1.1,0.9,3.3,'rect')
    s.win(((X(0.92),Y(0.14)),(X(0.92),Y(0.92))),0.917,1.1,0.9,3.3,'rect')
    s.win(((X(0.92),Y(0.14)),(X(0.92),Y(0.92))),0.083,1.1,4.1,6.4,'rect')
    s.win(((X(0.92),Y(0.14)),(X(0.92),Y(0.92))),0.250,1.1,4.1,6.4,'rect')
    s.win(((X(0.92),Y(0.14)),(X(0.92),Y(0.92))),0.417,1.1,4.1,6.4,'rect')
    s.win(((X(0.92),Y(0.14)),(X(0.92),Y(0.92))),0.583,1.1,4.1,6.4,'rect')
    s.win(((X(0.92),Y(0.14)),(X(0.92),Y(0.92))),0.750,1.1,4.1,6.4,'rect')
    s.win(((X(0.92),Y(0.14)),(X(0.92),Y(0.92))),0.917,1.1,4.1,6.4,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.14))),0.083,1.1,0.9,3.3,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.14))),0.250,1.1,0.9,3.3,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.14))),0.417,1.1,0.9,3.3,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.14))),0.583,1.1,0.9,3.3,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.14))),0.750,1.1,0.9,3.3,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.14))),0.917,1.1,0.9,3.3,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.14))),0.083,1.1,4.1,6.4,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.14))),0.250,1.1,4.1,6.4,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.14))),0.417,1.1,4.1,6.4,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.14))),0.583,1.1,4.1,6.4,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.14))),0.750,1.1,4.1,6.4,'rect')
    s.win(((X(0.08),Y(0.92)),(X(0.08),Y(0.14))),0.917,1.1,4.1,6.4,'rect')
    s.win(((X(0.08),Y(0.14)),(X(0.92),Y(0.14))),0.5,1.7,0.12,3.4,'door')
def finish(s):
    s.band(X(0.08),X(0.92),Y(0.14),Y(0.92),0,0.9,mat='trim',off=0.06)
    s.band(X(0.08),X(0.92),Y(0.14),Y(0.92),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    [s.column(X(f),Y(0.03),0,3.6,0.15) for f in (0.38,0.62)]; s.steps(((X(0.08),Y(0.08)),(X(0.92),Y(0.08))),0.5,w=2.8,top=1.0,n=5)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-l largest discrepancy): brick-red wall palette (was tan), four Corinthian porch columns with capitals/entablature on a raised platform with rails, and regular tall S windows.
    # Corinthian porch: 4 columns + capitals + entablature, raised platform/steps/rail, tall S windows
    s.box(X(0.30),X(0.70),Y(-0.03),Y(0.17),0,1.0,mat='trim')
    for f in (0.36,0.47,0.58,0.66): s.column(X(f),Y(0.02),1.0,3.85,0.23); s.box(X(f)-0.3,X(f)+0.3,Y(-0.01),Y(0.05),3.55,3.95,mat='trim')
    s.box(X(0.31),X(0.69),Y(-0.03),Y(0.18),3.9,4.3,mat='trim')
    s.rail(((X(0.32),Y(-0.01)),(X(0.44),Y(-0.01))),1.0,1.85,n=5); s.rail(((X(0.56),Y(-0.01)),(X(0.68),Y(-0.01))),1.0,1.85,n=5)
    for i in range(6): s.win(((X(0.08),Y(0.125)),(X(0.92),Y(0.125))),(i+0.5)/6,1.15,1.5,6.3,'rect')
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.0m, total 9.0m from Section 7/photo proportions; Overture height 6.137046813964844.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
