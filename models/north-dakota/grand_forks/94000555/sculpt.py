#!/usr/bin/env python3
"""Dinnie Apartments (94000555), 102--108 Fourth Ave. S, Grand Forks.
Evidence read/viewed 2026-12-30: Dinnie Apartments 2-story red brick flat roof prominent cornice 34x96ft four townhouses, full-width 1-story hipped porch gabled entrances; photo viewed. Footprint 289m2 matches 303m2 plan.
Match: score 15.3 dist 24.7m area 289m2 evidence ['dist 24.7m']. Identity accepted pending judge.
Anchor = footprint ring vertex-mean, never NRHP point. Frame u along longest
footprint edge (-0.61 deg), v across; X(f)/Y(f) map 0..1 across footprint extents.
No procedural generator; explicit massing, identity and finish below.
Rounds: stage-1 massing, stage-2 identity/openings, stage-3 materials/
finish candidate; stage-4 judge HELD (judge-n); stage-5 fix in refine() below."""
import math, sys
from pathlib import Path
REF='94000555'; NAME='Dinnie Apartments'; GERS='014a7fb5-94c8-409e-883a-109257c5e257'
ANG=-0.61; EAVE=7.5; TOTAL=8.2
WALL=[0.52, 0.24, 0.18, 1]; ROOF=[0.45, 0.38, 0.32, 1]; ACCENT=[0.24, 0.34, 0.40, 1]; TEXTURE='brick'
ANCHOR=(-97.02613623, 47.91819122)
FOOTPRINTS=[{'gersId': '014a7fb5-94c8-409e-883a-109257c5e257', 'version': 5, 'outline': [[-97.0262053, 47.9182624], [-97.0262061, 47.9182154], [-97.0262915, 47.918216], [-97.026293, 47.9181207], [-97.0262283, 47.9181202], [-97.0262287, 47.9180988], [-97.0260621, 47.9180976], [-97.0260609, 47.9181735], [-97.0260022, 47.918173], [-97.0260014, 47.9182216], [-97.0260499, 47.9182219], [-97.0260496, 47.9182469], [-97.0261142, 47.9182474], [-97.026114, 47.9182617], [-97.0262053, 47.9182624]]}]
HERE=Path(__file__).resolve().parent
ROOT=next(q for q in HERE.parents if (q/"pipeline/sculpt_lib.py").exists())
sys.path.insert(0,str(ROOT/"pipeline")); sys.path.insert(0,str(ROOT/"pipeline"/"manual"))
from sculpt_lib import UVSculptor, footprint_from_wkb, uv_transform, ModelSpec, write_model
PTS=footprint_from_wkb('0103000000010000000f000000d79efe58ad4158c0c092509f89f547402a9d595cad4158c07fd70c1588f547406b2a8bc2ae4158c0fc54151a88f5474047c7d5c8ae4158c0ec23a6fa84f54740b3ae76b9ad4158c0036674f684f54740dd2d24bbad4158c0993ff04284f5474091ca5e00ab4158c09f44df3884f54740144d56fbaa4158c0e54691b586f54740f0a72105aa4158c0fd885fb186f547409da9c601aa4158c08b3d0f4988f547401a2433cdaa4158c0497c934b88f54740ba04f1cbaa4158c0a2934a1d89f5474084bde4daab4158c08a517c2189f54740f0fd0ddaab4158c0ae55719989f54740d79efe58ad4158c0c092509f89f54740',-97.02613623,47.91819122)
T,_th=uv_transform(ANG)
UV=[(x*math.cos(_th)+y*math.sin(_th),-x*math.sin(_th)+y*math.cos(_th)) for x,y in PTS]
U0=min(q[0] for q in UV); U1=max(q[0] for q in UV)
V0=min(q[1] for q in UV); V1=max(q[1] for q in UV)
WD=U1-U0; DP=V1-V0
def X(f): return U0+f*WD
def Y(f): return V0+f*DP
def make(): return UVSculptor(PTS,T,_th)
def massing(s):
    s.walls(X(0.03),X(0.97),Y(0.03),Y(0.97),0,EAVE)
    s.box(X(0.03),X(0.97),Y(0.03),Y(0.97),EAVE,EAVE+0.45,mat='roof')
def identity(s):
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.062,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.188,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.312,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.438,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.688,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.812,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.938,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.062,1.1,4.05,5.95,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.188,1.1,4.05,5.95,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.312,1.1,4.05,5.95,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.438,1.1,4.05,5.95,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.562,1.1,4.05,5.95,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.688,1.1,4.05,5.95,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.812,1.1,4.05,5.95,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.938,1.1,4.05,5.95,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.062,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.188,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.312,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.438,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.562,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.688,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.812,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.938,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.062,1.1,4.05,5.95,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.188,1.1,4.05,5.95,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.312,1.1,4.05,5.95,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.438,1.1,4.05,5.95,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.562,1.1,4.05,5.95,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.688,1.1,4.05,5.95,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.812,1.1,4.05,5.95,'rect')
    s.win(((X(0.97),Y(0.97)),(X(0.03),Y(0.97))),0.938,1.1,4.05,5.95,'rect')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.167,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.833,1.1,0.90,2.80,'rect')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.167,1.1,4.05,5.95,'rect')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.500,1.1,4.05,5.95,'rect')
    s.win(((X(0.97),Y(0.03)),(X(0.97),Y(0.97))),0.833,1.1,4.05,5.95,'rect')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.167,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.500,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.833,1.1,0.90,2.80,'rect')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.167,1.1,4.05,5.95,'rect')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.500,1.1,4.05,5.95,'rect')
    s.win(((X(0.03),Y(0.97)),(X(0.03),Y(0.03))),0.833,1.1,4.05,5.95,'rect')
    s.win(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),0.5,1.7,0.12,3.0,'door')
def finish(s):
    s.band(X(0.03),X(0.97),Y(0.03),Y(0.97),0,0.85,mat='trim',off=0.06)
    s.band(X(0.03),X(0.97),Y(0.03),Y(0.97),EAVE-0.55,EAVE+0.05,mat='trim',off=0.10)
    s.brackets(((X(0.03),Y(0.03)),(X(0.97),Y(0.03))),EAVE-0.1,n=16)
    s.box(X(0.05),X(0.95),Y(0.03)-2.2,Y(0.03),2.9,3.25,mat='roof')
    [s.column(X(0.05+0.90*i/4),Y(0.03)-2.0,0,2.9) for i in range(5)]
    s.steps(((X(0.03),Y(0.03)-2.2),(X(0.97),Y(0.03)-2.2)),0.5,w=2.2,top=0.7)
def refine(s):
    # Stage-5 fix (2026-12-30, judge-n largest discrepancy): four townhouse divisions with piers, gabled entrances, paired regular windows per unit, full-width hipped porch on columns and prominent corbelled cornice (footprint extents vs 34x96ft plan and 24.7m match unchanged, still flagged; accent now glass).

    # four-townhouse divisions, gabled entrances, full-width hipped porch, prominent cornice
    for i in range(5): s.box(X(0.03+0.235*i)-0.28,X(0.03+0.235*i)+0.28,Y(0.03)-0.34,Y(0.03),0,EAVE,mat='trim')
    for i in range(4):
        c=0.1475+0.235*i
        s.win(((X(0.03),Y(0.03)-0.24),(X(0.97),Y(0.03)-0.24)),c,1.6,0.15,2.9,'door')
        s.roof_gable(X(c-0.075),X(c+0.075),Y(0.03)-2.7,Y(0.03)-0.7,3.55,4.65,axis='v')
        for dt in (-0.055,0.055):
            for h in (1.1,4.7): s.win(((X(0.03),Y(0.03)-0.20),(X(0.97),Y(0.03)-0.20)),c+dt,1.15,h,h+1.9,'rect')
    s.box(X(0.03),X(0.97),Y(0.03)-2.7,Y(0.03),0,0.45,mat='trim')
    s.roof_hip(X(0.03),X(0.97),Y(0.03)-2.7,Y(0.03)+0.2,3.15,4.0,1.6)
    for i in range(9): s.column(X(0.05+0.1125*i),Y(0.03)-2.45,0.45,3.15,r=0.14)
    s.band(X(0.03),X(0.97),Y(0.03),Y(0.97),EAVE-0.3,EAVE+0.65,mat='trim',off=0.34)
    s.brackets(((X(0.03),Y(0.03)-0.32),(X(0.97),Y(0.03)-0.32)),EAVE-0.45,n=18)
def build():
    s=make(); massing(s); identity(s); finish(s); refine(s); return s
SPEC=ModelSpec(REF,NAME,GERS,WALL,ROOF,ACCENT,TEXTURE,EAVE,TOTAL,'Eave 7.5m total 8.2m from Section 7/photo proportions; Overture height 7.522504806518555.',photo_credit='NRHP nomination Section 7/photos or labelled substitute')
def main():
    print(REF,write_model(SPEC,build().B.g,HERE,"candidate",stage=5,texture_from_stage=5,wall_color_from_stage=5))
if __name__=="__main__":
    main()
